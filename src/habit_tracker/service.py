from __future__ import annotations

from datetime import date
from typing import Dict, Optional, List

from .models import Habit
from .storage import HabitStorage

class HabitService:
    """
    High-level API for working with habits.
    This is what CLI, GUI or other modules will use or interact with.
    """

    def __init__(self, storage: Optional[HabitStorage] = None) -> None:
        self._storage = storage or HabitStorage()
        self._habits: Dict[str, Habit] = self._storage.load_habits()

    def list_habit(self) -> List[Habit]:
        """Returns a list of all habits."""
        return list(self._habits.values())
    
    def get_habit(self, habit_id: str) -> Optional[Habit]:
        """Retrieves a habit by its id."""
        return self._habits.get(habit_id)
    
    def add_habit(self, habit: Habit) -> None:
        """Adds a new habit and persists it."""
        if habit.id in self._habits:
            raise ValueError(f"Habit with id '{habit.id}' already exists.")

        self._habits[habit.id] = habit
        self._storage.save_habits(self._habits)
        return habit
    
    def update_habit(self, habit: Habit) -> None:
        """Updates an existing habit and persists it."""
        if habit.id not in self._habits:
            raise KeyError(f"Habit with id '{habit.id}' does not exist.")

        self._habits[habit.id] = habit
        self._storage.save_habits(self._habits)
        return habit
    
    def delete_habit(self, habit_id: str) -> None:
        """Deletes a habit by id"""
        if habit_id in self._habits:
            del self._habits[habit_id]
            self._storage.save_habits(self._habits)

    def record_for_habit(
        self,
        habit_id: str,
        value: float = 1.0,
        note: Optional[str] = None,
        on_date: Optional[date] = None,
    ) -> None:
        """Records a new entry for a specific habit."""
        habit = self.get_habit(habit_id)
        if habit is None:
            raise KeyError(f"Habit with id '{habit_id}' not found.")

        habit.record(value=value, note=note, on_date=on_date)
        self._storage.save_habits(self._habits)
    
    def daily_summary(self, day: Optional[date] = None) -> Dict[str, dict]:
        """
        Returns a simple summary of each habit for a given day:
        {
            "habit_id": {
                "name": str,
                "completed": bool,
                "total": float,
                "target": float
            },
            ...
        }
        """
        day = day or date.today()
        summary: Dict[str, dict] = {}

        for habit_id, habit in self._habits.items():
            total = habit.total_for_day(day)
            summary[habit_id] = {
                "name": habit.name,
                "completed": habit.was_completed_on(day),
                "total": total,
                "target": habit.target,
            }

        return summary