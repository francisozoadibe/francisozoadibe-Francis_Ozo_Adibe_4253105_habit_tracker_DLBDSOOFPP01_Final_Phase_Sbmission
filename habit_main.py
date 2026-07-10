"""
Main dashboard for CRUD operations using Questionary
"""
import questionary
from habit import Habit
from storage import load_habits, save_habits
from streak import calculate_streak

def dashboard():
    habits = load_habits()

    while True:
        action = questionary.select(
            "Choose an action:",
            choices=["Create Habit", "Update Habit", "Delete Habit", "View Habits", "Exit"]
        ).ask()

        if action == "Create Habit":
            name = questionary.text("Enter habit name:").ask()
            periodicity = questionary.select("Choose periodicity:", choices=["daily", "weekly"]).ask()
            habits[name] = {"periodicity": periodicity, "history": []}
            save_habits(habits)

        elif action == "Update Habit":
            name = questionary.select("Select habit:", choices=list(habits.keys())).ask()
            new_name = questionary.text("Enter new name:").ask()
            habits[new_name] = habits.pop(name)
            save_habits(habits)

        elif action == "Delete Habit":
            name = questionary.select("Select habit to delete:", choices=list(habits.keys())).ask()
            del habits[name]
            save_habits(habits)

        elif action == "View Habits":
            if not habits:
                print("Not habit found")
                continue

            for name, data in habits.items():
                habit_obj = Habit(name, data["periodicity"])
                habit_obj.history = data["history"]
                
                streak = calculate_streak(habit_obj)
                print(f"{name} ({data['periodicity']})-"
                f"Current Streak: {streak}['current_streak']", 
                f"Longest: {streak}['longest_streak']")
        
        elif action == "Exit":
            break

if __name__ == "__main__":
    dashboard()
