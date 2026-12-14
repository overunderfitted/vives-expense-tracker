"""Terminal menu."""
from ..reports.export import export_csv, export_excel
from ..repositories import CategoryRepository, ExpenseRepository

MENU = """
===== Expense Tracker =====
1. Show expenses
2. Show categories
3. Export report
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
            show_categories()
        elif choice == "3":
            export_report()
        elif choice == "0":
            print("Bye!")
            break
        else:
            print("Please choose a number from the menu.")
