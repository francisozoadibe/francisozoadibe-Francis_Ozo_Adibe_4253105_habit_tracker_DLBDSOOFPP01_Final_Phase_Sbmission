"""
analytics.py

Provides analytics functions for the Habit Tracker application.

This module works together with the Habit class and the
streak calculation module to provide useful statistics
about tracked habits.
"""

from streak import calculate_streak
from habit import Habit


def get_all_habits(habits):
    """
    Return all habits.

    Args:
        habits (list): List of Habit objects.

    Returns:
        list: All habits.
    """
    return habits


def get_habits_by_periodicity(habits, periodicity):
    """
    Filter habits by periodicity.

    Args:
        habits (list): List of Habit objects.
        periodicity (str): 'daily' or 'weekly'.

    Returns:
        list: Habits matching the given periodicity.
    """
    return list(filter(lambda habit: habit.periodicity == periodicity, habits))


def get_longest_streak_for_habit(habit):
    """
    Return the longest streak for a single habit.

    Args:
        habit (Habit): Habit object.

    Returns:
        int: Longest streak.
    """
    streak = calculate_streak(habit)
    return streak["longest_streak"]


def get_current_streak_for_habit(habit):
    """
    Return the current streak for a habit.

    Args:
        habit (Habit): Habit object.

    Returns:
        int: Current streak.
    """
    streak = calculate_streak(habit)
    return streak["current_streak"]


def get_habit_with_longest_streak(habits):
    """
    Find the habit with the longest streak.

    Args:
        habits (list): List of Habit objects.

    Returns:
        tuple:
            (Habit object, longest streak)

        Returns (None, 0) if no habits exist.
    """
    if not habits:
        return None, 0

    best_habit = max(
        habits,
        key=lambda habit: calculate_streak(habit)["longest_streak"]
    )

    return best_habit, calculate_streak(best_habit)["longest_streak"]


def get_completion_counts(habits):
    """
    Count the number of completions for each habit.

    Args:
        habits (list): List of Habit objects.

    Returns:
        dict:
            Habit names mapped to completion counts.
    """
    return {
        habit.name: len(habit.history)
        for habit in habits
    }


def get_total_completions(habits):
    """
    Calculate total habit completions.

    Args:
        habits (list): List of Habit objects.

    Returns:
        int: Total completions.
    """
    return sum(map(lambda habit: len(habit.history), habits))


def get_average_streak(habits):
    """
    Calculate the average longest streak of all habits.

    Args:
        habits (list): List of Habit objects.

    Returns:
        float:
            Average longest streak.
            Returns 0 if there are no habits.
    """
    if not habits:
        return 0

    longest = list(
        map(
            lambda habit: calculate_streak(habit)["longest_streak"],
            habits
        )
    )

    return sum(longest) / len(longest)


def display_analytics(habits):
    """
    Display analytics in a readable format.

    Args:
        habits (list): List of Habit objects.
    """
    print("\n========== HABIT ANALYTICS ==========\n")

    print(f"Total habits: {len(habits)}")
    print(f"Total completions: {get_total_completions(habits)}")
    print(f"Average longest streak: {get_average_streak(habits):.2f}")

    print("\nHabit Summary")

    for habit in habits:
        streak = calculate_streak(habit)

        print(f"\nHabit: {habit.name}")
        print(f"Periodicity: {habit.periodicity}")
        print(f"Completions: {len(habit.history)}")
        print(f"Current Streak: {streak['current_streak']}")
        print(f"Longest Streak: {streak['longest_streak']}")

    habit, streak = get_habit_with_longest_streak(habits)

    if habit:
        print("\n===================================")
        print(f"Best Performing Habit: {habit.name}")
        print(f"Longest Streak: {streak}")
        print("===================================\n")