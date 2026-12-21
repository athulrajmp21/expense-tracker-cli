import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "expenses.json"

def load_expenses():
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_expenses(expenses):
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=2)

def main():
    while True:
        print("\n1.Add 2.List 3.Delete 4.Quit\n")
        choice = input("> ").strip()

        if choice == "4":
            break
        print("Will be in the next update!!!")


if __name__ == "__main__":
    main()