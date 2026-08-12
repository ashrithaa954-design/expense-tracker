"""
Expense Tracker (CSV based)
Project: expense-tracker
"""

import csv
import os
from datetime import date

FILE_NAME = "expenses.csv"


def init_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Date", "Category", "Amount", "Note"])


def add_expense():
    category = input("Category (e.g. Food, Travel): ")
    amount = input("Amount: ")
    note = input("Note (optional): ")

    try:
        amount = float(amount)
    except ValueError:
        print("Invalid amount. Expense not added.\n")
        return

    with open(FILE_NAME, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date.today(), category, amount, note])

    print("Expense added!\n")


def view_expenses():
    if not os.path.exists(FILE_NAME):
        print("No expenses recorded yet.\n")
        return

    with open(FILE_NAME, "r") as f:
        reader = csv.reader(f)
        rows = list(reader)

    if len(rows) <= 1:
        print("No expenses recorded yet.\n")
        return

    print(f"{'Date':<12}{'Category':<15}{'Amount':<10}{'Note'}")
    print("-" * 50)
    total = 0
    for row in rows[1:]:
        print(f"{row[0]:<12}{row[1]:<15}{row[2]:<10}{row[3]}")
        total += float(row[2])
    print("-" * 50)
    print(f"Total spent: {total:.2f}\n")


def main():
    init_file()
    while True:
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Quit")
        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.\n")


if __name__ == "__main__":
    main()
