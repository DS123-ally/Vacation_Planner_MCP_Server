import requests
from dotenv import load_dotenv
import os
load_dotenv()

API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")

def get_tourist_places(city:str):
    url = "https://maps.googleapis.com/maps/api/place/textsearch/json"

    params={
        "query":f" Tourist attractions in {city}",
        "key":API_KEY
    }

    response = requests.get(url, params=params)
    data = response.json()

    status = data.get("status")
    if status != "OK":
        error_message = data.get("error_message") or data.get("status")
        return f"Google Places API error: {error_message}"

    places = []
    for place in data.get("results", []):
        places.append({
            "name": place.get("name"),
            "rating": place.get("rating"),
            "address": place.get("formatted_address")
        })

    return places

