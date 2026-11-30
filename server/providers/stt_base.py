"""Common interface for all speech-to-text (STT) providers.

Every provider takes a prepared audio file and returns a Transcript with
time-coded segments. To switch provider, change STT_PROVIDER in .env.
"""

import os
import subprocess
from abc import ABC, abstractmethod
from pathlib import Path

from server.schemas import Segment, Transcript


class SpeechToText(ABC):
    name = "base"

    @abstractmethod
    def transcribe(self, audio_path: Path, language_hint: str | None = None) -> Transcript:
        """language_hint: "kk", "ru", "mixed" or None (auto-detect)."""


def prepare_audio(source: Path, target: Path) -> Path:
    """Convert any audio file to mono 16 kHz WAV with ffmpeg (SPEC 7, step 1)."""
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-i", str(source),
         "-ac", "1", "-ar", "16000", str(target)],
        check=True,
    )
    return target


def words_to_segments(words: list[dict], max_pause: float = 1.0) -> list[Segment]:
    """Group word timestamps into sentence-like segments.

    A new segment starts after . ? ! or after a pause longer than `max_pause`.
    `words` items look like {"text": "...", "start": 1.2, "end": 1.5}.
    """
    segments: list[Segment] = []
    current: list[dict] = []

    def flush():
        if current:
            text = " ".join(w["text"].strip() for w in current).strip()
            segments.append(Segment(id=len(segments), start=current[0]["start"],
                                    end=current[-1]["end"], text=text))
            current.clear()

    for word in words:
        if current and word["start"] - current[-1]["end"] > max_pause:
            flush()
        current.append(word)
        if word["text"].strip().endswith((".", "?", "!")):
            flush()
    flush()
    return segments


def get_stt_provider(name: str | None = None) -> SpeechToText:
    """Create the provider chosen in .env (STT_PROVIDER) or by `name`."""
    name = (name or os.getenv("STT_PROVIDER", "openai_whisper")).lower()
    if name == "openai_whisper":
        from server.providers.stt_openai import OpenAISpeechToText
        return OpenAISpeechToText(model="whisper-1")
    if name == "openai_gpt4o":
        from server.providers.stt_openai import OpenAISpeechToText
        return OpenAISpeechToText(model=os.getenv("OPENAI_STT_MODEL", "gpt-4o-transcribe"))
    if name == "elevenlabs":
        from server.providers.stt_elevenlabs import ElevenLabsSpeechToText
        return ElevenLabsSpeechToText()
    if name == "local_whisper":
        from server.providers.stt_local_whisper import LocalWhisperSpeechToText
        return LocalWhisperSpeechToText()
    raise ValueError(f"Unknown STT provider: {name}")


ALL_PROVIDERS = ["openai_whisper", "openai_gpt4o", "elevenlabs", "local_whisper"]
