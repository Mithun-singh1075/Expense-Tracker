"""
Personal Expense & Budget Tracker
Course : Computational Thinking and Programming (2026CSAE100)
Team   : Nitheishwar (expense calculation), Neeraj (budget checking),
         Mithun Singh (presentation / PPT)
"""

import csv
import os
from datetime import date

EXPENSE_FILE = "expenses.csv"
BUDGET_FILE = "budget.txt"
CATEGORIES = ["Food", "Travel", "Shopping", "Bills", "Other"]


# ---------------------------------------------------------------
# CLASSES  (Activity 6 - Object Modeling)
# ---------------------------------------------------------------
class Entry:


    def __init__(self, amount):
        self.date = str(date.today())
        self.amount = amount


class Expense(Entry):


    def __init__(self, amount, category, description):
        super().__init__(amount)
        self.category = category
        self.description = description

    def to_row(self):
        return [self.date, self.amount, self.category, self.description]


class Budget:


    def __init__(self, limit=0):
        self.__limit = limit

    def get_limit(self):
        return self.__limit

    def set_limit(self, limit):
        self.__limit = limit


# ---------------------------------------------------------------
# HELPER FUNCTIONS  (input and file handling)
# ---------------------------------------------------------------
def get_number(message):

    while True:
        try:
            value = float(input(message))
            if value <= 0:
                print("  Amount must be greater than 0.")
            else:
                return value
        except ValueError:
            print("  Invalid input. Please enter a number.")


def load_expenses():

    expenses = []
    if os.path.exists(EXPENSE_FILE):
        with open(EXPENSE_FILE, newline="") as f:
            for row in csv.reader(f):
                e = Expense(float(row[1]), row[2], row[3])
                e.date = row[0]
                expenses.append(e)
    return expenses


def save_expense(expense):

    with open(EXPENSE_FILE, "a", newline="") as f:
        csv.writer(f).writerow(expense.to_row())


def load_budget():
    budget = Budget()
    if os.path.exists(BUDGET_FILE):
        with open(BUDGET_FILE) as f:
            budget.set_limit(float(f.read()))
    return budget


def save_budget(budget):
    with open(BUDGET_FILE, "w") as f:
        f.write(str(budget.get_limit()))


# ---------------------------------------------------------------
# EXPENSE CALCULATION MODULE  (Nitheishwar)
# ---------------------------------------------------------------
def add_expense():
    print("\nCategories:", ", ".join(f"{i}. {c}" for i, c in enumerate(CATEGORIES, 1)))
    choice = input("Choose category number: ")
    if not choice.isdigit() or not 1 <= int(choice) <= len(CATEGORIES):
        print("  Invalid category. Expense not added.")
        return
    amount = get_number("Enter amount (Rs): ")
    description = input("Short description: ")
    save_expense(Expense(amount, CATEGORIES[int(choice) - 1], description))
    print("  Expense saved.")


def view_expenses():
    expenses = load_expenses()
    if not expenses:
        print("\nNo expenses recorded yet.")
        return
    print(f"\n{'No':<4}{'Date':<12}{'Category':<10}{'Amount':>9}  Description")
    for i, e in enumerate(expenses, 1):
        print(f"{i:<4}{e.date:<12}{e.category:<10}{e.amount:>9.2f}  {e.description}")


def calculate_total(expenses):
    total = 0
    for e in expenses:
        total += e.amount
    return total


def category_totals(expenses):
    totals = {}
    for e in expenses:
        totals[e.category] = totals.get(e.category, 0) + e.amount
    return totals


# ---------------------------------------------------------------
# BUDGET CHECKING MODULE  (Neeraj)
# ---------------------------------------------------------------
def set_budget(budget):
    budget.set_limit(get_number("Enter monthly budget (Rs): "))
    save_budget(budget)
    print("  Budget saved.")


def check_budget(budget):

    total = calculate_total(load_expenses())
    limit = budget.get_limit()
    print(f"\nTotal spent : Rs {total:.2f}")
    print(f"Budget      : Rs {limit:.2f}")
    if limit == 0:
        print("Status      : No budget set. Please set a budget first.")
    elif total > limit:
        print(f"Status      : OVER BUDGET by Rs {total - limit:.2f}")
    else:
        if total >= 0.8 * limit:
            print(f"Status      : WARNING - {total / limit * 100:.0f}% of budget used")
        else:
            print(f"Status      : SAFE - Rs {limit - total:.2f} left")


# ---------------------------------------------------------------
# SUMMARY MODULE  (Activity 7 - Data Interpretation)
# ---------------------------------------------------------------
def show_summary():
    expenses = load_expenses()
    if not expenses:
        print("\nNo data to summarise.")
        return
    total = calculate_total(expenses)
    totals = category_totals(expenses)

    print("\n--- SUMMARY TABLE ---")
    print(f"{'Category':<10}{'Amount':>10}{'Share':>8}")
    for cat, amt in totals.items():
        print(f"{cat:<10}{amt:>10.2f}{amt / total * 100:>7.1f}%")
    print(f"{'TOTAL':<10}{total:>10.2f}")

    print("\n--- BAR CHART (each # = 5%) ---")
    for cat, amt in totals.items():
        print(f"{cat:<10}{'#' * int(amt / total * 20)} {amt:.0f}")

    top = max(totals, key=totals.get)
    print("\n--- KEY INSIGHTS ---")
    print(f"Number of expenses : {len(expenses)}")
    print(f"Average expense    : Rs {total / len(expenses):.2f}")
    print(f"Highest spending   : {top} (Rs {totals[top]:.2f})")


# ---------------------------------------------------------------
# MAIN MENU
# ---------------------------------------------------------------
def main():
    budget = load_budget()
    while True:
        print("\n===== EXPENSE & BUDGET TRACKER =====")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Set monthly budget")
        print("4. Check budget status")
        print("5. Summary report")
        print("6. Exit")
        choice = input("Enter choice (1-6): ")
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            set_budget(budget)
        elif choice == "4":
            check_budget(budget)
        elif choice == "5":
            show_summary()
        elif choice == "6":
            print("Thank you. Goodbye!")
            break
        else:
            print("  Invalid choice. Enter a number from 1 to 6.")


main()
