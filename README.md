# Advanced Productivity Assistant (Python)

A modular, test-driven Python project for tracking habits, generating weekly productivity reports, and analyzing daily reflections.

This project is designed as a **clean, extensible backend core** that can later be expanded with a CLI, GUI, or web/API layer.

---

## Features

### Habit Tracker
- Create and manage habits
- Track daily progress with multiple entries per day
- Supports different frequencies (daily, weekly, monthly)
- Calculates:
  - Daily totals
  - Completion status
  - Current streak
  - Last completed date

### eekly Report Generator
- Generates weekly summaries for all habits
- Calculates:
  - Total progress per habit
  - Number of completed days
- Handles edge cases:
  - Multiple entries on the same day
  - Empty weeks
  - Logs outside the selected week
- Fully unit-tested

### Daily Reflection Analyzer
- Structured foundation for analyzing daily reflections
- Designed for future extensions (sentiment analysis, AI summaries, etc.)

---

## Architecture & Design

The project follows **clean architecture principles** with clear separation of concerns:

src/
├── habit_tracker/
│ ├── models.py # Domain models
│ ├── storage.py # Persistence (JSON storage)
│ └── service.py # Business logic
│
├── weekly_report/
│ ├── models.py # Report DTOs
│ └── service.py # Report generation logic
│
├── reflection_analyzer/
│ ├── models.py
│ └── service.py
│
└── utils/

---

## Key design choices:
- **Domain-first modeling**
- **Service layer abstraction**
- **No framework lock-in**
- **Testable business logic**
- **Future-ready for CLI / GUI / API**

---

## Testing

The project uses **pytest** for automated testing.

Implemented tests include:
- Weekly report totals
- Completed-day calculations
- Empty data handling
- Multiple log entries per day

Run tests:

```bash
python -m pytest -q
```
---

## Data Storage
- Habits are persisted to a local JSON file:
```bash
data/habits.json
```
- The file is ignored by Git to avoid committing personal data.

---

## Getting Started
1. Clone repository
```bash
git clone git@github.com:trevoledrick/AdvancedProductivityAssistant.git
cd AdvancedProductivityAssistant
```
2. Create virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```
3. Install dependencies
```bash
pip install -r requirements.txt
```
4. Run tests
```bash
python -m pytest -q
```

---

## Tech Stack
- Python 3.11+
- Dataclasses
- Pytest
- JSON-based persistence

---

## Future Improvements
Planned extensions:
- Command-line interface (CLI)
- Web API layer
- AI-powered reflection analysis
- Visualization dashboard
- Database-backed storage (SQLite/PostgreSQL)

---

## Author
Trevo Ledrick
Software Developer

This project is part of my personal portfolio and ongoing skill development.