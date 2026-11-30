"""OpenAI speech-to-text: whisper-1 and gpt-4o-transcribe family.

Important difference (checked against the API docs, re-check before stage 2):
- whisper-1 returns segments with timestamps (response_format=verbose_json).
- gpt-4o-transcribe returns only plain text, so we get ONE segment without
  real timestamps. It is fine for measuring WER, but not enough for the
  "listen to the original" feature.
- gpt-4o-transcribe-diarize returns segments with timestamps and speakers
  (response_format=diarized_json).
The API accepts files up to 25 MB, so long recordings must be split (stage 2).
"""

import os
from pathlib import Path

import httpx

from server.providers.stt_base import SpeechToText
from server.schemas import Segment, Transcript

API_URL = "https://api.openai.com/v1/audio/transcriptions"


class OpenAISpeechToText(SpeechToText):
    def __init__(self, model: str = "whisper-1"):
        self.model = model
        self.name = f"openai:{model}"
        self.api_key = os.environ["OPENAI_API_KEY"]

    def transcribe(self, audio_path: Path, language_hint: str | None = None) -> Transcript:
        if self.model == "whisper-1":
            response_format = "verbose_json"
        elif "diarize" in self.model:
            response_format = "diarized_json"
        else:
            response_format = "json"

        form = {"model": self.model, "response_format": response_format, "temperature": "0"}
        if "diarize" in self.model:
            form["chunking_strategy"] = "auto"
        if language_hint in ("kk", "ru"):  # for mixed speech let the model detect
            form["language"] = language_hint
        if response_format == "verbose_json":
            form["timestamp_granularities[]"] = "segment"

        with open(audio_path, "rb") as audio:
            response = httpx.post(
                API_URL,
                headers={"Authorization": f"Bearer {self.api_key}"},
                data=form,
                files={"file": (audio_path.name, audio)},
                timeout=600,
            )
        response.raise_for_status()
        data = response.json()

        if data.get("segments"):
            segments = [
                Segment(id=i, start=s["start"], end=s["end"], text=s["text"].strip())
                for i, s in enumerate(data["segments"])
            ]
        else:
            segments = [Segment(id=0, start=0.0, end=float(data.get("duration", 0)),
                                text=data.get("text", "").strip())]

        language = data.get("language")
        return Transcript(
            language_detected=[language] if language else [],
            duration_sec=float(data.get("duration") or segments[-1].end),
            segments=segments,
        )
