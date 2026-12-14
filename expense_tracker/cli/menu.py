"""Terminal menu."""
from datetime import date

from ..models import Expense
from ..reports.export import export_csv, export_excel
from ..repositories import CategoryRepository, ExpenseRepository

MENU = """
===== Expense Tracker =====
1. Show expenses
2. Add expense
3. Show categories
4. Export report
0. Quit"""


def show_expenses():
    category_names = CategoryRepository().get_names()
    total = 0
    for expense in ExpenseRepository().get_all():
        print(expense.date, category_names[expense.category_id], expense.amount, expense.description)
        total += expense.amount
    print("Total:", round(total, 2))


def show_categories():
    for category in CategoryRepository().get_all():
        print(category.id, category.name, "- budget:", category.monthly_budget)


def add_expense():
    show_categories()
    category_id = int(input("Category id: "))
    if category_id not in CategoryRepository().get_names():
        print("That category does not exist.")
        return
    amount = float(input("Amount: "))
    description = input("Description: ")
    day = input("Date (YYYY-MM-DD, enter = today): ") or date.today().isoformat()
    date.fromisoformat(day)  # gives a ValueError if the date is wrong
    ExpenseRepository().add(Expense(category_id, amount, description, day))
    print("Expense added.")


def export_report():
    if input("1 = CSV, 2 = Excel: ") == "2":
        print("Saved to", export_excel())
    else:
        print("Saved to", export_csv())


def run():
    while True:
        print(MENU)
        print("\n")
        choice = input("Choose a number: ")
        if choice == "1":
            show_expenses()
        elif choice == "2":
            try:
                add_expense()
            except ValueError:
                print("Invalid input, the expense was not added.")
        elif choice == "3":
            show_categories()
        elif choice == "4":
            export_report()
        elif choice == "0":
            print("Bye!")
            break
        else:
            print("Please choose a number from the menu.")
