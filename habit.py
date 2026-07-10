"""
Habit Class using OOP concepts
"""

class Habit:
    def __init__(self, name: str, periodicity: str):
        """
        Initialize a habit.
        :param name: Name of the habit
        :param periodicity: 'daily' or 'weekly'
        """
        self.name = name
        self.periodicity = periodicity
        self.history = []  # list of completion dates (YYYY-MM-DD)

    def add_completion(self, date: str):
        """Add a completion date to the habit history."""
        self.history.append(date)

    def update_name(self, new_name: str):
        """Update habit name."""
        self.name = new_name

    def update_periodicity(self, new_periodicity: str):
        """Update habit periodicity."""
        self.periodicity = new_periodicity
