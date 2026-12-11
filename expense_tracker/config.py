"""Loads settings from the .env file."""
import os
from dotenv import load_dotenv

load_dotenv()

DB_PATH = os.getenv("DB_PATH")
CURRENCY = os.getenv("CURRENCY", "EUR")
DB_HOST = os.getenv("DB_HOST")
DB_DATABASE = os.getenv("DB_DATABASE")
DB_PORT = os.getenv("DB_PORT")
EXPORT_FOLDER = os.getenv("EXPORT_FOLDER", "exports")

if not DB_PATH:
    raise RuntimeError("DB_PATH is not set. Copy .env.example to .env and fill it in.")

if not CURRENCY:
    raise RuntimeError("CURRENCY is not set. Copy .env.example to .env and fill it in.")

if not EXPORT_FOLDER:
    raise RuntimeError("EXPORT_FOLDER is not set. Copy .env.example to .env and fill it in.")

if not DB_HOST:
    raise RuntimeError("DB_HOST is not set. Copy .env.example to .env and fill it in.")

if not DB_DATABASE:
    raise RuntimeError("DB_DATABASE is not set. Copy .env.example to .env and fill it in.")

if not DB_PORT:
    raise RuntimeError("DB_PORT is not set. Copy .env.example to .env and fill it in.")

