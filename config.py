import os
from dotenv import load_dotenv

# Yeh automatic background me aapke root ki .env file ko system path par append karega
load_dotenv()

class Settings:
    PROJECT_NAME: str = "AI Infrastructure Damage Command Dashboard"
    
    # Agar .env me ye variables milenge toh wahan se load honge, nahi toh fallback default text pick hoga
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/disaster_db")
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")

settings = Settings()