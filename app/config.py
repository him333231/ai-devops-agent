import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    LOG_FILE_PATH = os.getenv("LOG_FILE_PATH", "./logs/application.log")
    AI_PROVIDER = os.getenv("AI_PROVIDER", "openai").lower()
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
    GITHUB_REPO = os.getenv("GITHUB_REPO")
    AUTO_APPROVE = os.getenv("AUTO_APPROVE", "true").lower() == "true"
    
    # Safety configuration: Directories and files the AI is NEVER allowed to modify
    PROTECTED_FILES = {
        ".env", "package-lock.json", "node_modules", 
        "venv", ".git", "poetry.lock", "requirements.txt"
    }