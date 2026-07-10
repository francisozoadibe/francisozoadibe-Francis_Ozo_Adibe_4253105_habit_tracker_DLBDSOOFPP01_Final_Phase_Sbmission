"""
JSON storage functions for habits
"""
import json

FILE = "habits.json"

def load_habits():
    """Load habits from JSON file."""
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_habits(habits):
    """Save habits to JSON file."""
    with open(FILE, "w") as f:
        json.dump(habits, f, indent=4)
