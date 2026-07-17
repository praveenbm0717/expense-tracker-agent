import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Gemini API Key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Gemini Model
MODEL = "gemini-3.5-flash"

# Database File
DATABASE_FILE = "expenses.json"

# Application Name
APP_NAME = "Smart Expense Tracker AI"