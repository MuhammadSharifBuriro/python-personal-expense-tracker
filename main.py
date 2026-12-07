
import json
import os
from datetime import datetime

FILE_NAME = "expenses.json"


# Load expenses from JSON file
def load_expenses():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []

    return []


# Save expenses to JSON file
def save_expenses():
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(expenses, file, indent=4)
        print("Expenses saved successfully!")
    except OSError:
        print("Error: Unable to save expenses.")


expenses = load_expenses()


# Display menu
def show_menu():
    print("\n" + "=" * 40)
    print("       PERSONAL EXPENSE TRACKER")
    print("=" * 40)

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Search Expense")
    print("5. Delete Expense")
    print("6. Exit")

    print("=" * 40)


# Add new expense
def add_expense():
    print("\n--- ADD NEW EXPENSE ---")

    name = input("Enter expense name: ").strip()

    if not name:
        print("Expense name cannot be empty.")
        return

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Please enter a valid amount.")
        return

    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty.")
        return

    expense = {
        "id": max(
            (item["id"] for item in expenses),
            default=0
        ) + 1,
        "name": name,
        "amount": amount,
        "category": category,
        "date": datetime.now().strftime("%Y-%m-%d")
    }

    expenses.append(expense)
    save_expenses()

    print("\nExpense added successfully!")


# View all expenses
def view_expenses():
    print("\n--- EXPENSE HISTORY ---")

    if not expenses:
        print("No expenses found.")
        return

    for expense in expenses:
        print("-" * 35)
        print(f"ID       : {expense['id']}")
        print(f"Name     : {expense['name']}")
        print(f"Amount   : Rs. {expense['amount']:.2f}")
        print(f"Category : {expense['category']}")
        print(f"Date     : {expense['date']}")

    print("-" * 35)


# Calculate total expenses
def total_expenses():
    if not expenses:
        print("\nNo expenses available.")
        return

    total = sum(expense["amount"] for expense in expenses)

    print(f"\nTotal Expenses: Rs. {total:.2f}")


# Search expenses by category
def search_expense():
    print("\n--- SEARCH EXPENSE ---")

    category = input("Enter category to search: ").strip()

    results = [
        expense for expense in expenses
        if expense["category"].lower() == category.lower()
    ]

    if not results:
        print("No expenses found in this category.")
        return

    for expense in results:
        print("-" * 30)
        print(f"Name   : {expense['name']}")
        print(f"Amount : Rs. {expense['amount']:.2f}")
        print(f"Date   : {expense['date']}")


# Delete an expense
def delete_expense():
    print("\n--- DELETE EXPENSE ---")

    try:
        expense_id = int(input("Enter expense ID: "))
    except ValueError:
        print("Please enter a valid ID.")
        return

    for expense in expenses:
        if expense["id"] == expense_id:
            confirmation = input(
                f"Delete {expense['name']}? (yes/no): "
            ).strip().lower()

            if confirmation == "yes":
                expenses.remove(expense)
                save_expenses()
                print("Expense deleted successfully!")
            else:
                print("Deletion cancelled.")

            return

    print("Expense ID not found.")


# Main application
def main():
    while True:
        show_menu()

        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            total_expenses()

        elif choice == "4":
            search_expense()

        elif choice == "5":
            delete_expense()

        elif choice == "6":
            print("\nThank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please select 1-6.")


if __name__ == "__main__":
    main()
