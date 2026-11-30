"""Compare speech-to-text providers on our recorded test dialogues (stage 1).

For every recording in eval/audio/ (file name = dialogue folder name, e.g.
eval/audio/01_ru_therapist_pharyngitis.m4a) and every provider:
  1. convert audio to mono 16 kHz WAV (ffmpeg);
  2. send it to the provider (result is cached, so re-runs cost nothing);
  3. compute WER against script.txt and check which medication names were
     recognized (names listed in meta.json -> "drug_names").

Results are written to eval/results/stt_comparison.md and .csv.

Usage (from the repository root):
    python -m eval.compare_stt --providers openai_whisper elevenlabs
    python -m eval.compare_stt --providers openai_whisper --only 01_ru_therapist_pharyngitis
"""

import argparse
import csv
import os
import tempfile
import time
from pathlib import Path

from eval.dataset import load_all_dialogues
from eval.metrics import drug_name_found, word_errors
from server.providers.stt_base import ALL_PROVIDERS, get_stt_provider, prepare_audio
from server.schemas import Transcript

ROOT = Path(__file__).resolve().parent.parent
AUDIO_DIR = ROOT / "eval" / "audio"
RESULTS_DIR = ROOT / "eval" / "results"
CACHE_DIR = RESULTS_DIR / "transcripts"
AUDIO_EXTENSIONS = (".m4a", ".mp3", ".wav", ".ogg", ".opus", ".aac", ".flac", ".webm")


def load_env_file(path: Path) -> None:
    """Tiny .env reader: KEY=value lines go to os.environ (existing values win)."""
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def find_audio(dialogue_id: str) -> Path | None:
    for extension in AUDIO_EXTENSIONS:
        path = AUDIO_DIR / f"{dialogue_id}{extension}"
        if path.exists():
            return path
    return None


def transcribe_cached(provider_name: str, dialogue: dict, audio: Path) -> tuple[Transcript, float]:
    """Return (transcript, seconds spent). Uses the cache file if it exists."""
    cache_file = CACHE_DIR / provider_name / f"{dialogue['id']}.json"
    if cache_file.exists():
        return Transcript.model_validate_json(cache_file.read_text(encoding="utf-8")), 0.0

    provider = get_stt_provider(provider_name)
    with tempfile.TemporaryDirectory() as tmp:
        wav = prepare_audio(audio, Path(tmp) / "audio.wav")
        started = time.time()
        transcript = provider.transcribe(wav, language_hint=dialogue["meta"]["language"])
        seconds = time.time() - started

    cache_file.parent.mkdir(parents=True, exist_ok=True)
    cache_file.write_text(transcript.model_dump_json(indent=2), encoding="utf-8")
    return transcript, seconds


def evaluate(provider_name: str, dialogue: dict, transcript: Transcript, seconds: float) -> dict:
    hypothesis = transcript.full_text
    errors, ref_words = word_errors(dialogue["reference_text"], hypothesis)
    drugs = dialogue["meta"].get("drug_names", [])
    # exact: spelled correctly (Kazakh/Russian endings allowed);
    # close: small spelling mistakes allowed (an LLM can often still fix those).
    exact = [d for d in drugs if drug_name_found(d, hypothesis, threshold=1.0)]
    found = [d for d in drugs if drug_name_found(d, hypothesis)]
    return {
        "provider": provider_name,
        "dialogue": dialogue["id"],
        "language": dialogue["meta"]["language"],
        "ref_words": ref_words,
        "word_errors": errors,
        "wer": round(errors / ref_words, 4) if ref_words else 0.0,
        "drugs_total": len(drugs),
        "drugs_exact": len(exact),
        "drugs_found": len(found),
        "drugs_missed": ", ".join(d for d in drugs if d not in found),
        "has_timestamps": len(transcript.segments) > 1,
        "seconds": round(seconds, 1),
    }


def summarize(rows: list[dict], provider: str, language: str | None = None) -> dict:
    """Overall numbers for one provider (optionally only one language group).

    WER is "micro-averaged": all errors / all reference words, so long
    dialogues count more than short ones.
    """
    selected = [r for r in rows if r["provider"] == provider
                and (language is None or r["language"] == language)]
    if not selected:
        return {}
    errors = sum(r["word_errors"] for r in selected)
    words = sum(r["ref_words"] for r in selected)
    drugs_exact = sum(r["drugs_exact"] for r in selected)
    drugs_found = sum(r["drugs_found"] for r in selected)
    drugs_total = sum(r["drugs_total"] for r in selected) or 1
    return {
        "dialogues": len(selected),
        "wer": errors / words if words else 0.0,
        "drug_exact": drugs_exact / drugs_total,
        "drug_close": drugs_found / drugs_total,
    }


def write_report(rows: list[dict], providers: list[str]) -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    with open(RESULTS_DIR / "stt_comparison.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    lines = ["# STT comparison", "",
             "WER = word error rate (lower is better). "
             "Drug names = share of medication names recognized (higher is better): "
             "*exact* = spelled correctly, *close* = at most a small spelling mistake.", "",
             "| Provider | Dialogues | WER all | WER kk | WER ru | WER mixed "
             "| Drug names exact | Drug names close | Timestamps |",
             "|---|---|---|---|---|---|---|---|---|"]
    for provider in providers:
        total = summarize(rows, provider)
        if not total:
            continue
        by_lang = {lang: summarize(rows, provider, lang) for lang in ("kk", "ru", "mixed")}
        cells = [f"{by_lang[l]['wer']:.1%}" if by_lang[l] else "–" for l in ("kk", "ru", "mixed")]
        stamps = all(r["has_timestamps"] for r in rows if r["provider"] == provider)
        lines.append(f"| {provider} | {total['dialogues']} | {total['wer']:.1%} | "
                     + " | ".join(cells)
                     + f" | {total['drug_exact']:.0%} | {total['drug_close']:.0%}"
                     + f" | {'yes' if stamps else 'no'} |")

    lines += ["", "## Per dialogue", "",
              "| Provider | Dialogue | WER | Drugs exact | Drugs close | Missed drug names |",
              "|---|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r['provider']} | {r['dialogue']} | {r['wer']:.1%} | "
                     f"{r['drugs_exact']}/{r['drugs_total']} | {r['drugs_found']}/{r['drugs_total']} | "
                     f"{r['drugs_missed'] or '–'} |")

    (RESULTS_DIR / "stt_comparison.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--providers", nargs="+", default=["openai_whisper"], choices=ALL_PROVIDERS)
    parser.add_argument("--only", nargs="*", help="dialogue ids to run (default: all with audio)")
    args = parser.parse_args()

    load_env_file(ROOT / "server" / ".env")

    rows = []
    for dialogue in load_all_dialogues():
        if args.only and dialogue["id"] not in args.only:
            continue
        audio = find_audio(dialogue["id"])
        if audio is None:
            print(f"skip {dialogue['id']}: no audio file in eval/audio/")
            continue
        for provider_name in args.providers:
            try:
                transcript, seconds = transcribe_cached(provider_name, dialogue, audio)
            except Exception as error:  # one failure should not stop the whole run
                print(f"ERROR {provider_name} / {dialogue['id']}: {error}")
                continue
            row = evaluate(provider_name, dialogue, transcript, seconds)
            print(f"{provider_name:16} {dialogue['id']:40} WER {row['wer']:.1%}  "
                  f"drugs exact {row['drugs_exact']}/{row['drugs_total']}, "
                  f"close {row['drugs_found']}/{row['drugs_total']}")
            rows.append(row)

    if rows:
        write_report(rows, args.providers)
    else:
        print("Nothing to compare yet: put recordings into eval/audio/ (see eval/README.md).")


if __name__ == "__main__":
    main()
