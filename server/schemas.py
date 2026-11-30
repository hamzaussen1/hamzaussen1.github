"""Data shapes shared by the server and the evaluation scripts (SPEC section 8).

Stage 1 only needs Transcript. VisitCard is added in stage 2.
"""

from pydantic import BaseModel


class Segment(BaseModel):
    id: int
    start: float  # seconds from the beginning of the audio
    end: float
    text: str


class Transcript(BaseModel):
    language_detected: list[str] = []
    duration_sec: float = 0.0
    segments: list[Segment] = []

    @property
    def full_text(self) -> str:
        return " ".join(segment.text for segment in self.segments)
