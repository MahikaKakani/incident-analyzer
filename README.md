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

## How to Run

1. Install Python 3.
2. Open a terminal in the project directory.
3. Run:

   python main.py

## Future Improvements

- Add automated tests.
- Support additional incident filters.
- Build a REST API using FastAPI.