"""
Unittest for habit tracker
"""
import unittest
from habit import Habit
from streak import calculate_streak

class TestHabitTracker(unittest.TestCase):
    def test_daily_streak(self):
        habit = Habit("Meditation", "daily")
        habit.history = ["2026-07-01", "2026-07-02", "2026-07-03"]
        result = calculate_streak(habit)
        self.assertEqual(result["current_streak"], 3)
        self.assertEqual(result["longest_streak"], 3)

    def test_weekly_streak(self):
        habit = Habit("Reading", "weekly")
        habit.history = ["2026-07-01", "2026-07-08", "2026-07-15"]
        result = calculate_streak(habit)
        self.assertEqual(result["current_streak"], 3)
        self.assertEqual(result["longest_streak"], 3)

if __name__ == "__main__":
    unittest.main()
