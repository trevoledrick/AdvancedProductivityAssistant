from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from typing import List

from src.habit_tracker.models import Frequency

@dataclass
class WeeklyHabitSummary:
    habit_id: str
    habit_name: str
    total: float
    target: float
    completed_days: int
    frequency: Frequency

@dataclass
class WeeklyReport:
    """
    Weekly report containing summaries for multiple habits.
    """
    week_start: date
    week_end: date
    habits: List[WeeklyHabitSummary]
