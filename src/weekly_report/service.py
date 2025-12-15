from datetime import date, timedelta
from typing import List

from src.habit_tracker.models import Habit
from .models import WeeklyHabitSummary, WeeklyReport

class WeeklyReportService:
    """
    Service to generate weekly reports for habits.
    """

    def _start_of_week(self, day: date) -> date:
        """Returns the Monday of the week for the given day."""
        return day - timedelta(days=day.weekday())

    def generate(
            self,
            habits: List[Habit],
            week_start: date | None = None
    ) -> WeeklyReport:
        week_start = week_start or self._start_of_week(date.today())
        week_end = week_start + timedelta(days=6)

        summaries: List[WeeklyHabitSummary] = []

        for habit in habits:
            entries = [
                entry for entry in habit.log
                if week_start <= entry.date <= week_end
            ]
            total = sum(entry.value for entry in entries)

            unique_days = {entry.date for entry in entries}
            completed_days = sum(
                1 for day in unique_days
                if habit.was_completed_on(day)
            )

            summaries.append(
                WeeklyHabitSummary(
                    habit_id=habit.id,
                    habit_name=habit.name,
                    total=total,
                    target=habit.target,
                    completed_days=completed_days,
                    frequency=habit.frequency,
                )
            )

        return WeeklyReport(
            week_start=week_start,
            week_end=week_end,
            habits=summaries,
        )