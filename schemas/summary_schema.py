from pydantic import BaseModel
from typing import Literal


class SummaryOutput(BaseModel):
    title: str
    summary: str
    key_points: list[str]
    difficulty: Literal[
        "beginner",
        "intermediate",
        "advanced"
    ]