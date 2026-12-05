"""Environment settings. Override with environment variables in CI or locally."""
import os

UI_URL = os.getenv("UI_URL", "https://practicesoftwaretesting.com")
API_URL = os.getenv("API_URL", "https://api.practicesoftwaretesting.com")
