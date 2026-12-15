# vives-expense-tracker

Project for VIVES college: an expense tracker in Python that runs in the terminal.


## Features

- **Show expenses**: lists every expense, newest first, with its date, category, amount and description, followed by the total.
- **Add expense**: asks for a category, an amount, a description and a date (press Enter for today). Wrong input, such as text instead of a number or a date that does not exist, is refused and nothing is saved.
- **Show categories**: lists the categories with their id and monthly budget.
- **Export report**: saves all expenses to `exports/expenses.csv` or `exports/expenses.xlsx`.
- **Example data**: the first time you start the app, it fills the empty database with categories and a few expenses.

## Installation

You need Python 3.

```bash
# 1. Make a virtual environment and activate it
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 2. Install the packages
pip install -r requirements.txt

# 3. Make your own settings file
cp .env.example .env             # Windows: copy .env.example .env
```

## Starting the app

From the project folder:

```bash
python main.py
```

You will see this menu:

```text
===== Expense Tracker =====
1. Show expenses
2. Add expense
3. Show categories
4. Export report
0. Quit
```

Type a number and press Enter.

## Settings

The settings are in the `.env` file:

| Setting         | Meaning                                  | Example             |
|-----------------|------------------------------------------|---------------------|
| `DB_PATH`       | Where the database file is saved         | `data/expenses.db`  |
| `EXPORT_FOLDER` | Folder where the reports are saved       | `exports`           |

`DB_PATH` is required: the app stops with an error message if it is missing. The `.env` file, the database and the exports are not put in git (see `.gitignore`).

## How the code is organised

```text
main.py                    starts the app: makes the tables, adds example data, shows the menu
expense_tracker/
  config.py                reads the settings from .env
  database.py              opens the SQLite connection and makes the tables
  models/                  the Category and Expense classes
  repositories/            reading and saving categories and expenses in the database
  reports/export.py        writes the CSV and Excel reports
  cli/menu.py              the terminal menu and its options
scripts/
  seed_database.py         the example data
```

The code is split into layers. The menu (`cli`) never writes SQL itself: it asks a repository for the data. The repositories turn database rows into `Category` and `Expense` objects, so the rest of the app works with objects and not with raw rows.

### The database

There are two tables:

- `categories`: `id`, `name` (unique), `monthly_budget`
- `expenses`: `id`, `category_id` (points to a category), `amount`, `description`, `date` (text, `YYYY-MM-DD`)

You can also add the example data without starting the menu:

```bash
python -m scripts.seed_database
```

It only adds data when the database has no categories yet.

## Packages used

- `python-dotenv` reads the settings from the `.env` file.
- `openpyxl` writes the Excel report.
- `sqlite3` and `csv` come with Python, so you don't install them.
