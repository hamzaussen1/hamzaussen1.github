"""Local Whisper via faster-whisper (free, runs on your own computer).

Install separately: pip install faster-whisper
The "large-v3" model needs a strong computer (ideally an NVIDIA GPU);
"small" or "medium" run on a normal laptop but make more mistakes.
Set LOCAL_WHISPER_MODEL in .env to choose. Any CTranslate2-converted
Whisper model from Hugging Face also works (e.g. a Kazakh fine-tune).
"""

import os
from pathlib import Path

from server.providers.stt_base import SpeechToText
from server.schemas import Segment, Transcript


class LocalWhisperSpeechToText(SpeechToText):
    def __init__(self):
        from faster_whisper import WhisperModel  # imported here: optional dependency

        model_name = os.getenv("LOCAL_WHISPER_MODEL", "large-v3")
        self.name = f"local:{model_name}"
        self.model = WhisperModel(model_name, device="auto", compute_type="int8")

    def transcribe(self, audio_path: Path, language_hint: str | None = None) -> Transcript:
        language = language_hint if language_hint in ("kk", "ru") else None
        raw_segments, info = self.model.transcribe(str(audio_path), language=language,
                                                   temperature=0.0)
        segments = [
            Segment(id=i, start=s.start, end=s.end, text=s.text.strip())
            for i, s in enumerate(raw_segments)
        ]
        return Transcript(
            language_detected=[info.language],
            duration_sec=info.duration,
            segments=segments,
        )
