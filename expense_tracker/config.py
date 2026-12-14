"""Loads settings from the .env file."""
import os

from dotenv import load_dotenv

load_dotenv()

DB_PATH = os.getenv("DB_PATH")
EXPORT_FOLDER = os.getenv("EXPORT_FOLDER", "exports")

if not DB_PATH:
    raise RuntimeError("DB_PATH is not set. Copy .env.example to .env and fill it in.")
