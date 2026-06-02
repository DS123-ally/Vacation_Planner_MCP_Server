import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Vacation Planner")

@mcp.tool()
def hello(name: str) -> str:
    """Say hello."""
    return f"Hello {name}"



## Tool For Searching Flights

@mcp.tool()

def search_flights(
    departure:str,
    arrival:str
):
    """Search for flights between two airports."""

    from server.services.aviationstack_service import get_flights
    
    return get_flights(dep_iata=departure, arr_iata=arrival)


## Tool For Getting Weather 

@mcp.tool()
def weather(city:str):
    """Get current weather for a city."""
    from server.services.weather_service import get_weather
    return get_weather(city)



## Tool for Getting Tourist Places

@mcp.tool()

def tourist_places(city:str):
    """Get Top Attractive Tourist places in a city."""
    
    from server.services.places_service import get_tourist_places

    return get_tourist_places(city)




if __name__ == "__main__":
    mcp.run()
