"""
THE APP:
ISS location tracker that fetches real-time coordinates of the
International Space Station using the Open Notify API.

WHAT TO FIGURE OUT:
- How do you make an API request with requests library?
- How do you parse JSON data from an API response?
- How do you access nested values in a JSON/dictionary?
- How do you extract specific data fields?
- What does .json() method do?

START HERE:
First, just try to make the API request and print the response.
Then work on converting it to JSON format.
Finally, extract the latitude and longitude values.

KEY CONCEPT:
Use requests.get() to fetch data from a URL.
Use .json() to convert the response to a Python dictionary.
Access nested dictionary values with bracket notation: data["key"]["subkey"]
API returns data in JSON format which Python treats as dictionaries.
"""

# Import the requests library
import requests
from datetime import datetime
from zoneinfo import ZoneInfo
import csv
import os


# Define the API URL
# (Open Notify ISS location API endpoint)
URL = "http://api.open-notify.org/iss-now.json"
FILENAME = "iss_location_data.csv"
HEADERS = ["utc_date", "utc_time", "lat", "lon", "india_date", "india_time"]


def fetch_current_position(url):
    """Make API request and fetch ISS position data: Latitude, Longitude"""
    response = requests.get(url)
    data = response.json()
    lat = float(data["iss_position"]["latitude"])
    lon = float(data["iss_position"]["longitude"])
    timestamp = int(data["timestamp"])
    return lat, lon, timestamp


def get_date_time(timestamp):
    """Convert timestamp to date and time"""
    dt_utc = datetime.fromtimestamp(timestamp=timestamp, tz=ZoneInfo('UTC'))
    dt_india = dt_utc.astimezone(ZoneInfo('Asia/Kolkata'))
    utc_str = dt_utc.strftime("%Y-%m-%d %H:%M:%S")
    india_str = dt_india.strftime("%Y-%m-%d %H:%M:%S")
    return tuple(utc_str.split()), tuple(india_str.split())


def save_tracking_data(data):
    """SAVE ISS location tracking data to CSV file"""
    file_exists = os.path.isfile(FILENAME)
    write_header = not file_exists or os.path.getsize(FILENAME) == 0

    with open(FILENAME, 'a', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=HEADERS)
        if write_header:
            writer.writeheader()
        writer.writerow(data)



def display_results(lat, lon, utc, india):
    """Display results on terminal"""
    print("ISS Location Tracker")
    print("=====================\n")
    print("Fetching current ISS location...\n")
    print("International Space Station Position:")
    print("-------------------------------------\n")
    print(f"ISS Latitude: {lat}")
    print(f"ISS Longitude: {lon}\n")
    print("Location retrieved successfully!")
    print(f"UTC: Date: {utc[0]}, Time: {utc[1]}")
    print(f"India: Date: {india[0]}, Time: {india[1]}\n")


if __name__ == "__main__":
    # Fetch the ISS location data
    lat, lon, timestamp = fetch_current_position(URL)
    utc, india = get_date_time(timestamp)

    # Location tracking details for writing to CSV file
    csv_data = {
        "utc_date": utc[0],
        "utc_time": utc[1],
        "lat": f"{lat:.5f}",
        "lon": f"{lon:.5f}",
        "india_date": india[0],
        "india_time": india[1]
    }

    # Display the results
    display_results(lat, lon, utc, india)

    # Save ISS location tracking data
    save_tracking_data(csv_data)
    print(f"ISS location tracking details saved! -> File: {FILENAME}")
