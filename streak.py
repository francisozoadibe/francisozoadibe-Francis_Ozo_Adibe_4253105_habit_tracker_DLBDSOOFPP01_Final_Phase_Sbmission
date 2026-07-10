"""
Streak calculation functions
"""
from datetime import datetime, timedelta

def calculate_streak(habit):
    """
    Calculate current streak based on periodicity.
    :param habit: Habit object
    :return: streak length
    """
    if not habit.history:
        return 0

    dates = sorted([datetime.strptime(d, "%Y-%m-%d") for d in habit.history])
    streak = 1
    longest = 1

    for i in range(1, len(dates)):
        if habit.periodicity == "daily":
            if (dates[i] - dates[i-1]).days == 1:
                streak += 1
            else:
                streak = 1
        elif habit.periodicity == "weekly":
            if (dates[i] - dates[i-1]).days <= 7:
                streak += 1
            else:
                streak = 1
        longest = max(longest, streak)

    return {"current_streak": streak, "longest_streak": longest}
