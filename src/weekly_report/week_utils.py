from __future__ import annotations

from datetime import date, timedelta
from typing import Tuple

def week_bounds(day: date) -> Tuple[date, date]:
    """
    Returns (monday, sunday) for the week that 'day' belongs to.
    Monday is first day of the week.
    """
    monday = day - timedelta(days=day.weekday())
    sunday = monday + timedelta(days=6)
    return monday, sunday