import os
from dotenv import load_dotenv
load_dotenv()
API_BASE_URL = "https://dataservice.accuweather.com"
API_KEY = os.getenv("ACCUWEATHER_API_KEY", "").strip()
LANGUAGE = os.getenv("ACCUWEATHER_LANGUAGE", "en-us")
REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "15"))
def validate_config():
    if not API_KEY:
        raise RuntimeError("ACCUWEATHER_API_KEY is missing. Configure your .env file.")
