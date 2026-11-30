"""ElevenLabs Scribe speech-to-text.

Scribe supports Kazakh and Russian and returns a timestamp for every word.
We group words into segments with words_to_segments().
"""

import os
from pathlib import Path

import httpx

from server.providers.stt_base import SpeechToText, words_to_segments
from server.schemas import Transcript

API_URL = "https://api.elevenlabs.io/v1/speech-to-text"


class ElevenLabsSpeechToText(SpeechToText):
    def __init__(self):
        self.model = os.getenv("ELEVENLABS_STT_MODEL", "scribe_v1")
        self.name = f"elevenlabs:{self.model}"
        self.api_key = os.environ["ELEVENLABS_API_KEY"]

    def transcribe(self, audio_path: Path, language_hint: str | None = None) -> Transcript:
        form = {"model_id": self.model, "timestamps_granularity": "word"}
        if language_hint in ("kk", "ru"):
            form["language_code"] = language_hint

        with open(audio_path, "rb") as audio:
            response = httpx.post(
                API_URL,
                headers={"xi-api-key": self.api_key},
                data=form,
                files={"file": (audio_path.name, audio)},
                timeout=600,
            )
        response.raise_for_status()
        data = response.json()

        # "words" also contains spacing and sound events; keep real words only.
        words = [w for w in data.get("words", []) if w.get("type", "word") == "word"]
        segments = words_to_segments(words)
        language = data.get("language_code")
        return Transcript(
            language_detected=[language] if language else [],
            duration_sec=segments[-1].end if segments else 0.0,
            segments=segments,
        )
