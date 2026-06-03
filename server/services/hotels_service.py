import requests
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")

def search_hotels(city: str):

    url = "https://maps.googleapis.com/maps/api/place/textsearch/json"

    params = {
        "query": f"hotels in {city}",
        "key": API_KEY
    }

    response = requests.get(url, params=params)

    data = response.json()

    hotels = []

    for hotel in data.get("results", [])[:10]:
        hotels.append({
            "name": hotel.get("name"),
            "rating": hotel.get("rating"),
            "address": hotel.get("formatted_address")
        })

    return hotels