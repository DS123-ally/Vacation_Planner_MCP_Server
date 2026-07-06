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
