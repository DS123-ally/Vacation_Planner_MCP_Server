import requests
from dotenv import load_dotenv
import os
import logging

from server.utils.config import SERP_API_KEY

load_dotenv()

logger = logging.getLogger(__name__)


def _parse_serp_hotels(data):
    hotels = []
    local = data.get("local_results") or data.get("local_results")
    if isinstance(local, dict):
        candidates = local.get("places") or local.get("results") or []
    else:
        candidates = local or data.get("organic_results") or []

    for h in candidates[:15]:
        name = h.get("title") or h.get("name")
        address = h.get("address") or h.get("formatted_address")
        rating = h.get("rating")
        hotels.append({"name": name, "rating": rating, "address": address})

    return hotels


def search_hotels(city: str):
    """Search hotels using SerpAPI (Google Maps engine). Returns list or error dict."""
    if not SERP_API_KEY:
        return {"error": "SERP_API_KEY not configured"}

    url = "https://serpapi.com/search.json"
    params = {
        "engine": "google_maps",
        "q": f"hotels in {city}",
        "api_key": SERP_API_KEY,
    }

    try:
        resp = requests.get(url, params=params, timeout=10)
        resp.raise_for_status()
    except requests.RequestException as exc:
        logger.exception("SerpAPI request failed for hotels")
        return {"error": f"request error: {exc}"}

    try:
        data = resp.json()
    except ValueError:
        return {"error": "invalid JSON from SerpAPI"}

    if data.get("error"):
        return {"error": data.get("error")}

    hotels = _parse_serp_hotels(data)
    if not hotels:
        return {"error": "no hotels found"}

    return hotels