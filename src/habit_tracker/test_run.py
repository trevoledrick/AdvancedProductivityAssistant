from datetime import date
from src.habit_tracker.models import Habit, Frequency, Unit
from src.habit_tracker.storage import HabitStorage

def main():
    store = HabitStorage()

    # 1) Create a habit
    habit = Habit(
        id="read-20",
        name="Read 20 minutes",
        category="learning",
        frequency=Frequency.DAILY,
        target=20,
        unit=Unit.MINUTES,
    )

    # 2) Save it
    store.add_habit(habit)

    # 3) Load all habits
    habits = store.load_habits()
    print("Loaded habits:", list(habits.keys()))

    # 4) Record progress
    habits["read-20"].record(value=25, note="Read some system design")
    store.update_habit(habits["read-20"])

    # 5) Reload and verify
    habits2 = store.load_habits()
    h = habits2["read-20"]
    print("Total today:", h.total_for_day(date.today()))
    print("Completed today:", h.was_completed_on(date.today()))
    print("Current streak:", h.current_streak())

if __name__ == "__main__":
    main()
