from __future__ import annotations
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta, timezone
from enum import Enum
from typing import List, Optional

class Frequency(Enum):
    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"

class Unit(Enum):
    COUNT = "count"
    MINUTES = "minutes"
    HOURS = "hours"

@dataclass
class HabitLogEntry:
    """Represents a single log entry for a habit."""
    date: date
    value: float = 1.0
    note: Optional[str] = None

@dataclass
class Habit:
    """
    Represents a habit with its tracking details.
    Examples: "Read 20 minutes", "Walk 5k steps", "Meditate".
    """

    id: str
    name: str
    category: Optional[str] = None
    frequency: Frequency = Frequency.DAILY
    target: float = 1.0
    unit: Unit = Unit.COUNT
    is_active: bool = True

    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    log: List[HabitLogEntry] = field(default_factory=list)

    def record(self, value: float = 1.0, note: Optional[str] = None, on_date: Optional[date] = None) -> None:
        """Records a new entry for the habit."""
        entry_date = on_date or date.today()
        self.log.append(HabitLogEntry(date=entry_date, value=value, note=note))

    def total_for_day(self, day: date) -> float:
        """Calculates the total value logged for a specific day."""
        return sum(entry.value for entry in self.log if entry.date == day)
    
    def was_completed_on(self, day: date) -> bool:
        """Checks if the habit was completed on a given day."""
        return self.total_for_day(day) >= self.target
    
    def current_streak(self, today: Optional[date] = None) -> int:
        """Calculates the current streak of days the habit has been completed."""
        today = today or date.today()
        streak = 0
        day_check = today

        while self.was_completed_on(day_check):
            streak += 1
            day_check -= timedelta(days=1)

        return streak
    
    def last_completed_on(self) -> Optional[date]:
        """Finds the most recent date the habit was completed."""
        completed = []

        unique_dates = {entry.date for entry in self.log}
        for day in unique_dates:
            if self.was_completed_on(day):
                completed.append(day)
        
        return max(completed) if completed else None