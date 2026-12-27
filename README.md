# Incident Analyzer

A Python application that reads incident records from a JSON file
and generates a summary based on status and priority.

## Features

- Loads incident data from JSON.
- Counts total and open incidents.
- Identifies high-priority incidents.
- Counts open, high-priority incidents.
- Returns IDs of open incidents.
- Handles missing files and invalid JSON.
- Skips non-dictionary records.

## Technologies

- Python
- JSON

## FastAPI Integration

The application provides REST API endpoints using FastAPI.

### Endpoints

- GET /health: Returns application health status.
- GET /welcome: Returns a welcome message.
- GET /summary: Analyzes incidents from incidents.json.
- POST /analyze: Accepts incident records and returns analysis.

### Request Validation

Pydantic validates incoming incident records:
- ID must be an integer.
- Priority must be High, Medium, or Low.
- Status must be Open or Closed.

### Running the API

Install dependencies:

    python -m pip install -r requirements.txt

Start the server:

    python -m uvicorn api:app --reload

Open http://127.0.0.1:8000/docs to test the endpoints.

## How to Run

1. Install Python 3.
2. Open a terminal in the project directory.

## Future Improvements

- Add automated tests.
- Support additional incident filters.