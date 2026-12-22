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

def add_expense(expenses):
    while True:
        try:
            amount = float(input("Amount: "))
            if amount > 0:
                break
            print("Amount must be greater than 0")
        except ValueError:
            print("Enter a valid amount!!")

    category = input("Category: ").strip()
    date = input("Date: ").strip()
    note = input("Note: ").strip()

    expenses.append({"Amount": amount, "Category": category, "Date": date, "Note": note})
    print("Added successfully!!")

def list_expenses(expenses):
    if not expenses:
        print("Empty list")
        return False
    for i,item in enumerate(expenses):
        print(f"\n{i+1}.")
        for k,v in item.items():
            print(k,":",v)
    return True

def delete_expense(expenses):
    if list_expenses(expenses):
        try:
            idx = int(input(f"\nEnter the number of item (1 - {len(expenses)})"))
            if 1 <= idx <= len(expenses):
                expenses.pop(idx-1)
            else:
                print("There is no such item")
        except ValueError:
            print("Enter a valid value!!")

def total_by_category_expense(expenses):
    if not expenses:
        print("Empty list")
        return 
    totals = {}
    for item in expenses:
        category = item["Category"].lower()
        totals[category] = totals.get(category, 0) + item["Amount"]

    for category, amount in totals.items():
        print(category.upper(), ":", amount)

    

def main():
    expenses = load_expenses()
    while True:
        print("\n1.Add 2.List 3.Delete 4.Total by Category 5.Quit\n")
        choice = input("> ").strip()

        if choice == "5":
            print("Will see you later, have a good day!!")
            break

        elif choice == "1":
            add_expense(expenses)
        elif choice == "2":
            list_expenses(expenses)
        elif choice == "3":
            delete_expense(expenses)
        elif choice == "4":
            total_by_category_expense(expenses)
        else:
            print("Enter a valid input!!")
            continue

        save_expenses(expenses)



if __name__ == "__main__":
    main()