from expense_tracker.cli.menu import run
from expense_tracker.database import create_tables
from scripts.seed_database import seed

create_tables()
seed()
run()
