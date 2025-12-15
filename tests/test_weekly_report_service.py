from datetime import date
import pytest

from src.habit_tracker.models import Habit, HabitLogEntry, Frequency, Unit
from src.weekly_report.service import WeeklyReportService


def test_weekly_report_basic_totals_and_completed_days():
    """
    Verifiserer:
    - week_start / week_end
    - total summeres riktig for uka
    - completed_days teller antall unike dager der habit var completed
    """

    service = WeeklyReportService()

    # Vi setter en konkret uke (mandag -> søndag)
    week_start = date(2025, 12, 8)  # Mandag
    # week_end blir automatisk 2025-12-14

    # Habit: lesing 20 min per dag (target=20)
    habit = Habit(
        id="read-20",
        name="Read 20 minutes",
        category="learning",
        frequency=Frequency.DAILY,
        target=20,
        unit=Unit.MINUTES,
    )

    # Logg innenfor uke:
    # - 2025-12-08: 25 (completed)
    # - 2025-12-09: 10 + 15 = 25 (completed, samme dag flere entries)
    # - 2025-12-10: 5 (not completed)
    habit.log.append(HabitLogEntry(date=date(2025, 12, 8), value=25, note="ok"))
    habit.log.append(HabitLogEntry(date=date(2025, 12, 9), value=10, note="part1"))
    habit.log.append(HabitLogEntry(date=date(2025, 12, 9), value=15, note="part2"))
    habit.log.append(HabitLogEntry(date=date(2025, 12, 10), value=5, note="low"))

    # Logg utenfor uke (skal ignoreres):
    habit.log.append(HabitLogEntry(date=date(2025, 12, 7), value=100, note="outside"))

    report = service.generate(habits=[habit], week_start=week_start)

    assert report.week_start == week_start
    assert report.week_end == date(2025, 12, 14)
    assert len(report.habits) == 1

    summary = report.habits[0]
    assert summary.habit_id == "read-20"
    assert summary.habit_name == "Read 20 minutes"

    # Totalt innenfor uke: 25 + 10 + 15 + 5 = 55
    assert summary.total == 55

    # Completed days:
    # - 12/08 completed
    # - 12/09 completed (selv om 2 entries)
    # - 12/10 ikke completed
    assert summary.completed_days == 2


def test_weekly_report_empty_logs_gives_zeroes():
    service = WeeklyReportService()

    week_start = date(2025, 12, 8)

    habit = Habit(
        id="meditate",
        name="Meditate",
        frequency=Frequency.DAILY,
        target=1,
        unit=Unit.COUNT,
    )

    report = service.generate(habits=[habit], week_start=week_start)
    summary = report.habits[0]

    assert summary.total == 0
    assert summary.completed_days == 0
