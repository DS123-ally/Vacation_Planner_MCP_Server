from dotenv import load_dotenv
import os

load_dotenv()

AVIATIONSTACK_API_KEY = os.getenv("AVIATIONSTACK_API_KEY")
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
GOOGLE_MAPS_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")
SERP_API_KEY = os.getenv("SERP_API_KEY") or os.getenv("RAPIDAPI_KEY")
