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

## Cost Estimation Tool

@mcp.tool()
def cost_estimation(
    days: int,
    hotel_cost_per_night: int,
    flight_cost: int,
    daily_food_cost: int = 1000,
    activities_cost_per_day: int = 8000
):
    """Estimate total cost of a trip."""
    hotel_cost = days * hotel_cost_per_night
    food_cost = days * daily_food_cost
    activities_cost = days * activities_cost_per_day

    total_cost = (
        hotel_cost +
        food_cost +
        activities_cost 
        + flight_cost
    )
    return {
        "hotel_cost": hotel_cost,
        "food_cost": food_cost,
        "activities_cost": activities_cost,
        "flight_cost": flight_cost,
        "total_cost": total_cost
    }


## Tool for Searching Hotels

@mcp.tool()
def hotel_search(city: str):
    """Search for hotels in a city."""
    from server.services.hotels_service import search_hotels
    return search_hotels(city)


## Vacation Itinerary Planning Tool

@mcp.tool()
def plan_vacation(
    departure_airport: str,
    destination_city: str,
    days: int,
):
    """Plan a vacation itinerary."""
    flights_result = search_flights(departure=departure_airport, arrival=destination_city)

    weather_result = weather(city=destination_city)

    hotels_result = hotel_search(city=destination_city)

    tourist_places_result = tourist_places(city=destination_city)

    # normalize errors: services may return {"error": ...}
    service_errors = {}

    if isinstance(hotels_result, dict) and "error" in hotels_result:
        service_errors["hotels"] = hotels_result["error"]
        hotels_result = []

    if isinstance(tourist_places_result, dict) and "error" in tourist_places_result:
        service_errors["places"] = tourist_places_result["error"]
        tourist_places_result = []

    # allow weather/flight errors through as-is (they may be dicts too)

    cost_result = cost_estimation(
        days=days,
        hotel_cost_per_night=5000,
        flight_cost=10000,
        daily_food_cost=1000,
        activities_cost_per_day=2000
    )

    itinerary = []

    for day in range(1, days + 1):
        if tourist_places_result and day <= len(tourist_places_result):
            place = tourist_places_result[day - 1]
        else:
            place = "Free Exploration"

        itinerary.append({
            "day": day,
            "activity": place
        })

    result = {
        "destination": destination_city,
        "trip_duration": f"{days} Days",
        "weather": weather_result,
        "recommended_hotels": hotels_result[:5] if hotels_result else [],
        "tourist_places": tourist_places_result[:10] if tourist_places_result else [],
        "estimated_cost": cost_result,
        "itinerary": itinerary,
        "flight_information": flights_result
    }

    if service_errors:
        result["service_errors"] = service_errors

    return result


    

if __name__ == "__main__":
    mcp.run()
