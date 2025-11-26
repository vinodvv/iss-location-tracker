# ISS Location Tracker
ISS Location Tracker is a Python application that fetches and logs the real-time position of the International Space Station (ISS). It collects latitude, longitude, and timestamps from the Open Notify API, displays the results in both UTC and India Standard Time (IST), and saves the tracking data into a CSV file for future reference.

## Features
- Live ISS Position Fetching: Retrieves the current location (latitude and longitude) of the ISS using the Open Notify public API.

- Time Zone Conversion: Automatically converts the retrieved timestamp to both UTC and India Standard Time (Asia/Kolkata).

- Terminal Display: Shows formatted results and position information in the terminal.

- CSV Logging: Appends each retrieval to iss_location_data.csv, including date, time (UTC and IST), and coordinates.

- Resilient Error Handling: Gracefully handles network and data parsing errors.

## Installation
1. Clone this repository or download the script.
2. Install requirements:
```bash
   pip install requests 
```
Python 3.9+ is required (for zoneinfo support).

## Usage
Launch the script from the terminal:
```bash
    python iss_location_tracker.py
```
- Output will be printed to the terminal.
- Every fetch also appends a new row to iss_location_data.csv

## Output CSV Structure
The data is saved in the following columns:

| utc_date   | utc_time | lat      | lon      | india_date | india_time |
| ---------- | -------- | -------- | -------- | ---------- | ---------- |
| YYYY-MM-DD | HH:MM:SS | XX.XXXXX | XX.XXXXX | YYYY-MM-DD | HH:MM:SS   |

## API Reference
- Open Notify ISS Location API

## License
Distributed under the MIT License. See LICENSE for more details.

## Acknowledgments
- Open Notify for providing the free, public API for ISS location tracking.

Feel free to modify this template further for your GitHub or documentation needs!