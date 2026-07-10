"""
Pytest tests for habit tracker
"""
import pytest
from habit import Habit
from streak import calculate_streak

def test_daily_streak():
    habit = Habit("Exercise", "daily")
    habit.history = ["2026-07-01", "2026-07-02", "2026-07-03", "2026-07-04"]
    result = calculate_streak(habit)
    assert result["current_streak"] == 4
    assert result["longest_streak"] == 4

def test_weekly_streak():
    habit = Habit("Jogging", "weekly")
    habit.history = ["2026-07-01", "2026-07-08", "2026-07-15", "2026-07-22"]
    result = calculate_streak(habit)
    assert result["current_streak"] == 4
    assert result["longest_streak"] == 4
