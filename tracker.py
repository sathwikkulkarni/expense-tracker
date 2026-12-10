import json
import os

FILE_NAME = "expenses.json"

def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)

def main():
    expenses = load_expenses()

    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Spent")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            try:
                amount = float(input("Enter amount: "))
            except ValueError:
                print("Invalid amount. Please enter a number.")
                continue
            category = input("Enter category (e.g., Food, Travel): ").strip()
            note = input("Enter a short note: ").strip()
            expenses.append({"amount": amount, "category": category, "note": note})
            save_expenses(expenses)
            print("Expense saved!")

        elif choice == "2":
            if not expenses:
                print("No expenses recorded yet.")
            else:
                print("\n--- Your Expenses ---")
                for idx, item in enumerate(expenses, start=1):
                    print(f"{idx}. ₹{item['amount']:.2f} | {item['category']} - {item['note']}")

        elif choice == "3":
            total = sum(item["amount"] for item in expenses)
            print(f"\nTotal Spent: ₹{total:.2f}")

        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-4.")

if __name__ == "__main__":
    main()