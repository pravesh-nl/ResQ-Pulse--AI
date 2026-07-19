import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    PROJECT_NAME = "AI Infrastructure Damage Command Dashboard"

    DATABASE_URL = os.getenv(
        "DATABASE_URL",
        "sqlite:///./disaster_db.db"
    )

    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

    GNANI_API_KEY = os.getenv("GNANI_API_KEY", "").strip()

    GNANI_BASE_URL = os.getenv(
        "GNANI_BASE_URL",
        "https://api.gnani.ai"
    )

    GNANI_TIMEOUT = int(
        os.getenv("GNANI_TIMEOUT", "30")
    )

    GNANI_LANGUAGE = os.getenv(
        "GNANI_LANGUAGE",
        "en-IN"
    )

    GNANI_ENABLE = (
        os.getenv("GNANI_ENABLE", "true").lower() == "true"
    )

    GNANI_MAX_RETRIES = int(
        os.getenv("GNANI_MAX_RETRIES", "3")
    )

settings = Settings()