import requests
from dotenv import load_dotenv
import os

from server.utils.config import AVIATIONSTACK_API_KEY

load_dotenv()

API_KEY = os.getenv("AVIATIONSTACK_API_KEY")

def get_flights(dep_iata: str, arr_iata: str):

    url = "https://api.aviationstack.com/v1/flights"

    params = {
        "access_key": AVIATIONSTACK_API_KEY,
        "dep_iata": dep_iata,
        "arr_iata": arr_iata
    }

    response = requests.get(url, params=params)

    return response.json()

