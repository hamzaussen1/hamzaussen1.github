"""Reading the test dialogues from eval/dialogues/.

Each dialogue is a folder:
    eval/dialogues/01_ru_therapist_pharyngitis/
        script.txt          - the text people read when recording
        meta.json           - language, specialty, medication names to check
        expected_card.json  - the "correct" visit card written by hand

script.txt format:
    # comment line (ignored)
    [stage direction, ignored]
    Врач: spoken text
    Пациент: spoken text

Only the spoken text (after "Name:") is used as the reference for WER.
"""

import json
import re
from pathlib import Path

DIALOGUES_DIR = Path(__file__).parent / "dialogues"

# "Врач: ..." / "Дәрігер: ..." / "Мама: ..." -> speaker label up to 20 chars.
_SPEAKER = re.compile(r"^\s*([^:\[\]#]{1,20}):\s*(.*)$")
_STAGE_DIRECTION = re.compile(r"\[[^\]]*\]")


def parse_script(text: str) -> list[dict]:
    """Return a list of spoken lines: [{"id": 0, "speaker": "Врач", "text": "..."}]."""
    lines = []
    for raw in text.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        match = _SPEAKER.match(raw)
        if not match:
            continue
        speaker, spoken = match.group(1).strip(), match.group(2)
        spoken = " ".join(_STAGE_DIRECTION.sub("", spoken).split())
        if spoken:
            lines.append({"id": len(lines), "speaker": speaker, "text": spoken})
    return lines


def load_dialogue(folder: Path) -> dict:
    script = parse_script((folder / "script.txt").read_text(encoding="utf-8"))
    meta = json.loads((folder / "meta.json").read_text(encoding="utf-8"))
    card_path = folder / "expected_card.json"
    card = json.loads(card_path.read_text(encoding="utf-8")) if card_path.exists() else None
    return {
        "id": folder.name,
        "meta": meta,
        "lines": script,
        "reference_text": " ".join(line["text"] for line in script),
        "expected_card": card,
    }


def load_all_dialogues() -> list[dict]:
    folders = sorted(p for p in DIALOGUES_DIR.iterdir() if (p / "script.txt").exists())
    return [load_dialogue(folder) for folder in folders]
