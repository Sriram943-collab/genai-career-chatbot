import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    MODEL_NAME = "gemini-2.5-flash"
    MAX_HISTORY_LENGTH = 6
    TEMPERATURE = 0.7
    MAX_OUTPUT_TOKENS = 2048