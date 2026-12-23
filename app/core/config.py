import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Application settings
APP_NAME = "AI Resume Analyzer"

# Gemini API configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)

# File upload configuration
MAX_FILE_SIZE_MB = int(os.getenv("MAX_FILE_SIZE_MB", 5))

# LLM retry configuration
MAX_RETRIES = int(os.getenv("MAX_RETRIES", 3))

# Estimated API pricing configuration
COST_PER_MILLION_INPUT_TOKENS = float(
    os.getenv("COST_PER_MILLION_INPUT_TOKENS", 0)
)

COST_PER_MILLION_OUTPUT_TOKENS = float(
    os.getenv("COST_PER_MILLION_OUTPUT_TOKENS", 0)
)