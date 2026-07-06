import requests
from dotenv import load_dotenv
import os
import logging

from server.utils.config import SERP_API_KEY

load_dotenv()

logger = logging.getLogger(__name__)


def _parse_serp_places(data):
    # SerpAPI returns local results under a few possible keys; try common paths
    places = []
    local = data.get("local_results") or data.get("local_results")
    if isinstance(local, dict):
        candidates = local.get("places") or local.get("results") or []
    else:
        candidates = local or data.get("organic_results") or []

    for p in candidates:
        name = p.get("title") or p.get("name") or p.get("title_no_highlight")
        address = p.get("address") or p.get("formatted_address") or p.get("snippet")
        rating = p.get("rating")
        places.append({"name": name, "rating": rating, "address": address})

    return places


def get_tourist_places(city: str):
    """Return a list of tourist places using SerpAPI (Google Maps engine).
    Returns {'error': message} on failure.
    """
    if not SERP_API_KEY:
        return {"error": "SERP_API_KEY not configured"}

    url = "https://serpapi.com/search.json"
    params = {
        "engine": "google_maps",
        "q": f"Tourist attractions in {city}",
        "api_key": SERP_API_KEY,
    }

    try:
        resp = requests.get(url, params=params, timeout=10)
        resp.raise_for_status()
    except requests.RequestException as exc:
        logger.exception("SerpAPI request failed for places")
        return {"error": f"request error: {exc}"}

    try:
        data = resp.json()
    except ValueError:
        return {"error": "invalid JSON from SerpAPI"}

    # If SerpAPI indicates an error
    if data.get("error"):
        return {"error": data.get("error")}

    places = _parse_serp_places(data)
    if not places:
        return {"error": "no places found"}

    return places

