"""Export all expenses to a CSV or Excel file."""
import csv
import os

from openpyxl import Workbook

from ..config import EXPORT_FOLDER
from ..repositories import CategoryRepository, ExpenseRepository


def get_rows():
    category_names = CategoryRepository().get_names()
    rows = [["Date", "Category", "Description", "Amount"]]
    for expense in ExpenseRepository().get_all():
        rows.append([expense.date, category_names[expense.category_id], expense.description, expense.amount])
    return rows


def export_csv():
    os.makedirs(EXPORT_FOLDER, exist_ok=True)
    path = os.path.join(EXPORT_FOLDER, "expenses.csv")
    with open(path, "w", newline="") as file:
        csv.writer(file).writerows(get_rows())
    return path


def export_excel():
    os.makedirs(EXPORT_FOLDER, exist_ok=True)
    path = os.path.join(EXPORT_FOLDER, "expenses.xlsx")
    workbook = Workbook()
    for row in get_rows():
        workbook.active.append(row)
    workbook.save(path)
    return path
