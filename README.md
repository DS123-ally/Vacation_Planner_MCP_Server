# Vacation Planner MCP Server

Simple MCP server exposing travel-related tools (flights, weather, hotels, places, cost estimation, itinerary planning).

## Setup

1. Create and activate a Python virtual environment (Windows PowerShell):

```powershell
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
. .venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
# or
pip install .
```

3. Create a `.env` file in the project root with the following keys:

```
AVIATIONSTACK_API_KEY=your_key
OPENWEATHER_API_KEY=your_key
GOOGLE_MAPS_API_KEY=your_key
```

## Run

Start the MCP server from the project root:

```powershell
python -m server.main
```

This will start the MCP CLI and register the tools defined in `server/main.py`.

## Notes
- The project expects Python >= 3.14 and the dependencies listed in `pyproject.toml`.
- If you prefer, install dependencies with `pip install mcp[cli] python-dotenv requests`.

## Architecture

This project is built using the **FastMCP** framework to expose a set of travel-related tools via the Model Context Protocol (MCP).

### Project Structure
- **`server/main.py`**: The entry point of the application. It initializes the FastMCP server and registers all the available tools using the `@mcp.tool()` decorator.
- **`server/services/`**: Contains the core business logic and API integrations for fetching data.
  - `aviationstack_service.py`: Integrates with the Aviationstack API for flight searches.
  - `weather_service.py`: Fetches current weather data for given cities.
  - `places_service.py`: Retrieves tourist attractions and points of interest.
  - `hotels_service.py`: Searches for available hotels and accommodations.
- **`server/utils/`**: Utility modules such as `config.py` for managing environment variables and application settings.
- **`server/tools/`**: Additional tool implementations or definitions separated by domain.

### Available Tools
- `hello`: A simple greeting tool.
- `search_flights`: Searches for flights between departure and arrival airports.
- `weather`: Retrieves current weather conditions for a destination.
- `tourist_places`: Finds top tourist attractions in a city.
- `hotel_search`: Looks up recommended hotels in a specified city.
- `cost_estimation`: Calculates the estimated cost of a trip based on hotel, flight, food, and activities.
- `plan_vacation`: An orchestration tool that aggregates data from the other services to generate a complete vacation itinerary and cost summary.
