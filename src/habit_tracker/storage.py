from __future__ import annotations

import json
from datetime import date, datetime
from pathlib import Path
from typing import List, Optional, Dict

from .models import Habit, HabitLogEntry, Frequency, Unit

class HabitStorage:
    """Handles saving and loading habits to/from a JSON file."""

    def __init__(self, path: Optional[Path] = None) -> None:
        if path is None:
            project_root = Path(__file__).resolve().parents[2]
            data_dir = project_root / "data"
            data_dir.mkdir(parents=True, exist_ok=True)
            self.path = data_dir / "habits.json"
        else:
            self.path = Path(path)
            self.path.parent.mkdir(parents=True, exist_ok=True)

    def _load_raw(self) -> Dict:
        if not self.path.exists():
            return {"habits": []}
    
        try:
            with self.path.open("r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return {"habits": []}
        
    def _save_raw(self, data: Dict) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)

        with self.path.open("w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def habit_to_dict(self, habit: Habit) -> Dict:
        return {
            "id": habit.id,
            "name": habit.name,
            "category": habit.category,
            "frequency": habit.frequency.value,
            "target": habit.target,
            "unit": habit.unit.value,
            "is_active": habit.is_active,
            "created_at": habit.created_at.isoformat(),
            "log": [
                {
                    "date": entry.date.isoformat(),
                    "value": entry.value,
                    "note": entry.note,
                }
                for entry in habit.log
            ],
        }
    
    def habit_from_dict(self, data: Dict) -> Habit:
        habit = Habit(
            id=data["id"],
            name=data["name"],
            category=data.get("category"),
            frequency=Frequency(data["frequency"]),
            target=float(data.get("target", 1.0)),
            unit=Unit(data["unit"]),
            is_active=data.get("is_active", True),
            created_at=datetime.fromisoformat(data["created_at"]),
        )

        for entry_data in data.get("log", []):
            habit.log.append(
                HabitLogEntry(
                    date=date.fromisoformat(entry_data["date"]),
                    value=float(entry_data.get("value", 1.0)),
                    note=entry_data.get("note"),
                )
            )

        return habit
    
    def load_habits(self) -> dict[str, Habit]:
        raw_data = self._load_raw()
        items = raw_data.get("habits", [])

        habits: dict[str, Habit] = {}

        for item in items:
            try:
                habit = self.habit_from_dict(item)
                habits[habit.id] = habit
            except Exception as e:
                print(f"Error loading habit {item.get('id', 'unknown')}: {e}")

        return habits
    
    def save_habits(self, habits: dict[str, Habit]) -> None:
        payload = [self.habit_to_dict(h) for h in habits.values()]
        self._save_raw({"habits": payload})

    def add_habit(self, habit: Habit) -> dict[str, Habit]:
        habits = self.load_habits()
        habits[habit.id] = habit
        self.save_habits(habits)
        return habits

    def get_habit_by_id(self, habit_id: str) -> Optional[Habit]:
        habits = self.load_habits()
        return habits.get(habit_id)
    
    def update_habit(self, habit: Habit) -> dict[str, Habit]:
        habits = self.load_habits()
        if habit.id in habits:
            habits[habit.id] = habit
            self.save_habits(habits)
        return habits

    def delete_habit(self, habit_id: str) -> dict[str, Habit]:
        habits = self.load_habits()
        if habit_id in habits:
            del habits[habit_id]
            self.save_habits(habits)
        return habits