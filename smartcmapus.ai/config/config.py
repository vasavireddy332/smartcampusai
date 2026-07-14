import os
from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

try:
    from dotenv import load_dotenv
    # Load environment variables from .env file
    load_dotenv(dotenv_path=BASE_DIR / '.env')
except ImportError:
    # Fallback when running on systems without python-dotenv or when variables are injected by OS
    pass

class Config:
    """Application configuration loaded from environment variables."""
    
    # Security
    SECRET_KEY = os.getenv("SECRET_KEY", "smart_campus_ai_default_secret_key_98765")
    
    # API Keys
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
    HF_TOKEN = os.getenv("HF_TOKEN", "")

    # Paths
    USERS_DB_PATH = BASE_DIR / "users.json"
    CAMPUS_DB_PATH = BASE_DIR / "data" / "campus_data.json"
    ASSETS_DIR = BASE_DIR / "assets"
    
    # App Settings
    APP_NAME = "Smart Campus AI"
    DEBUG = False
