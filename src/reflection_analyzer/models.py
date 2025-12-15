from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from enum import Enum
from typing import List


class Sentiment(Enum):
    POSITIVE = "positive"
    NEUTRAL = "neutral"
    NEGATIVE = "negative"


@dataclass
class ReflectionAnalysis:
    day: date
    sentiment: Sentiment
    score: int  # enkel score: positive ord - negative ord
    keywords: List[str]
    highlights: List[str]
    summary: str
