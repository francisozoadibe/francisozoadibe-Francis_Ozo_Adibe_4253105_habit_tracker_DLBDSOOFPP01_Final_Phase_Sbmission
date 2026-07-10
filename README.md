# Habit Tracker Application

## Overview

Habit Tracker is a command-line application built with both **Object-Oriented Programming (OOP)** and **Functional Programming (FP)** principles.

The application allows users to:

- Create habits
- Read/View habits
- Update habits
- Delete habits
- Record habit completions
- Store habits in JSON format
- Calculate current streaks
- Calculate longest streaks
- Test business logic with both Pytest and Unittest

---

# Project Structure

```text
habit_tracker/
│
├── habit_main.py         # User dashboard and application entry point
├── habit.py              # Habit class (OOP)
├── storage.py            # JSON persistence layer
├── streaks.py            # Streak calculations (FP)
├── habits.json           # Database storage
├── test_pytest.py        # Pytest tests
├── test_unittest.py      # Unittest tests
└── README.md
```

---





## Install Dependencies

```bash
pip install questionary, pytest
```

---

# Running the Application

```bash
python habit_main.py
```

Dashboard Options:

```text
Create
Update
Delete
Record Completion
View Stats
Exit
```

---

# Example Workflow

## Create a Habit

```text
Habit Name: Read
Periodicity: daily
```

## Record Completion

```text
Habit Name: Read
Completion Date: 2026-01-01
```

## View Statistics

```text
Read
Current Streak: 5
Longest Streak: 15
```

---

# Object-Oriented Programming Design

The application uses OOP through the Habit class.

Responsibilities:

- Store habit information
- Store completion history
- Serialize data
- Deserialize data

Core methods:

```python
add_completion()
to_dict()
from_dict()
```

---

# Functional Programming Design

The streak module uses pure functions.

Examples:

```python
current_streak()
longest_streak()
```

Characteristics:

- Stateless
- Reusable
- Testable
- Deterministic

---

# UML Class Diagram (OOP)

```mermaid
classDiagram

class Habit {
    +name: str
    +periodicity: str
    +completions: List[str]
    +add_completion(date)
    +to_dict()
    +from_dict()
}

class Storage {
    +load_habits()
    +save_habits()
}

class HabitMain {
    +create_habit()
    +update_habit()
    +delete_habit()
    +record_completion()
    +show_stats()
}

HabitMain --> Habit
Storage --> Habit
HabitMain --> Storage
```

---

# UML Functional Programming Diagram

```mermaid
flowchart LR

A[Habit Object] --> B[current_streak]
A --> C[longest_streak]

B --> D[Current Streak Result]
C --> E[Longest Streak Result]
```

The functions receive data and return results without modifying external state.

---

# Activity Diagram

```mermaid
flowchart TD

Start --> Dashboard

Dashboard --> Create
Dashboard --> Update
Dashboard --> Delete
Dashboard --> Record
Dashboard --> Stats
Dashboard --> Exit

Create --> SaveJSON
Update --> SaveJSON
Delete --> SaveJSON
Record --> SaveJSON
Stats --> Dashboard
SaveJSON --> Dashboard
Exit --> End
```

---

# Streak Calculation Rules

## Daily Habit

Valid streak:

```text
2026-01-01
2026-01-02
2026-01-03
2026-01-04
```

Difference between dates = 1 day.

## Weekly Habit

Valid streak:

```text
2026-01-01
2026-01-08
2026-01-15
2026-01-22
```

Difference between dates = 7 days.

The streak algorithm respects habit periodicity.

---

# Testing

## Running Pytest

```bash
pytest test_pytest.py -v
```

## Running Unittest

```bash
python -m unittest test_unittest.py
```

---

# Four Weeks of Sample Data

Daily Habit Example:

```text
Week 1: Jan 01 - Jan 07
Week 2: Jan 08 - Jan 14
Week 3: Jan 15 - Jan 21
Week 4: Jan 22 - Jan 28
```

Weekly Habit Example:

```text
Jan 01
Jan 08
Jan 15
Jan 22
```

These datasets are used to validate streak calculations.

---

# Architecture Summary

| Component | Purpose |
|-----------|---------|
| habit.py | OOP domain model |
| storage.py | JSON persistence |
| streaks.py | Functional analytics |
| habit_main.py | User dashboard |
| test_pytest.py | Pytest validation |
| test_unittest.py | Unittest validation |

---

# Future Improvements

- Habit analytics dashboard
- Monthly habit tracking
- SQLite support
- CSV export
- Data visualization
- Reminder notifications
- Achievement badges
- Advanced reporting

---

Author: Francis Ozo Adibe Project
