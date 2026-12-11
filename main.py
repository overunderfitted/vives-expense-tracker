from datetime import date

from expense_tracker.models import Category, Expense
from expense_tracker.repositories import CategoryRepository, ExpenseRepository
from scripts.seed_database import clear_database, seed


def test_repositories():
    """Try every repository method once and print the results."""
    categories = CategoryRepository()
    expenses = ExpenseRepository()

    print("\n-- CategoryRepository.add")
    category = next((c for c in categories.get_all() if c.name == "Test category"), None)
    if category is None:
        category = categories.add(Category("Test category", 50))
    else:
        print("(already exists, reusing it)")
    print(category)

    print("\n-- CategoryRepository.get_all")
    for c in categories.get_all():
        print(c)

    print("\n-- ExpenseRepository.add")
    expense = expenses.add(Expense(category.id, 9.99, "Test expense"))
    print(expense)

    print("\n-- ExpenseRepository.get_by_id")
    print(expenses.get_by_id(expense.id))

    print("\n-- ExpenseRepository.update (amount 9.99 -> 20)")
    expense.amount = 20
    expenses.update(expense)
    print(expenses.get_by_id(expense.id))

    print("\n-- ExpenseRepository.get_all")
    for e in expenses.get_all():
        print(e)

    month = date.today().strftime("%Y-%m")
    print(f"\n-- ExpenseRepository.totals_per_category({month!r})")
    for row in expenses.totals_per_category(month):
        print(row)

    print("\n-- ExpenseRepository.delete (on a temporary expense)")
    temporary = expenses.add(Expense(category.id, 1, "To be deleted"))
    expenses.delete(temporary.id)
    print("get_by_id after delete:", expenses.get_by_id(temporary.id))

    print("\nAll repository methods ran without errors. Test data is kept.\n")


def main():
    #seed()  # adds example data if the database is empty

    print("=== Expense Tracker ===")
    while True:
        choice = input("t = test repositories, s = reseed, c = clear, q = quit: ").strip().lower()
        if choice == "t":
            test_repositories()
        elif choice == "s":
            seed(reset=True)
        elif choice == "c":
            clear_database()
        elif choice == "q":
            print("Bye!")
            break
        else:
            print("Not implemented yet.")


if __name__ == "__main__":
    main()
