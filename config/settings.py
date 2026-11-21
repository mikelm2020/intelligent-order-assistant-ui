import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")


API_BASE_URL = os.getenv(
    "API_BASE_URL",
    "http://localhost:8000/api/v1",
).rstrip("/")

API_TIMEOUT = float(os.getenv("API_TIMEOUT", "30"))
