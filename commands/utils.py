import json
import os


EXPENSES_FILE = "expenses.json"

def read_expenses():
    if not os.path.isfile(EXPENSES_FILE):
        return []
    try:
        with open(EXPENSES_FILE, 'r') as file:
            return json.load(file)

    except json.JSONDecodeError:
        print("The JSON file is corrupt.")
        user_input = input("Do you want to delete the corrupt file and proceed? (y/N): ").strip().lower()

        if user_input == "y":
            os.remove(EXPENSES_FILE)
            print("The file has been deleted.")
            return []
        else:
            print("Please delete the corrupt file manually to proceed.")
            exit(1)

def write_expenses(expenses):
    with open(EXPENSES_FILE, 'w') as file:
        json.dump(expenses, file, indent=4)

def get_month_text(month):
    return [
        "January","February","March","April","May","June","July","August","September","October","November","December"
    ][month-1] if month else ""

