"""
ISS Location Tracker App

This Python application tracks the current location of the International Space Station (ISS)
using the Open Notify API (http://api.open-notify.org/iss-now.json).
It fetches real-time latitude, longitude, and timestamp data for the ISS position.
The timestamp is converted to both UTC and India Standard Time (Asia/Kolkata timezone) for user convenience.

The app displays the current ISS coordinates along with the respective dates and times in
UTC and IST on the terminal. It also saves the tracking data in a CSV file named
"iss_location_data.csv" with columns for UTC date and time, latitude, longitude, and India date and time.

Key features include:

Real-time API data fetching with error handling for network issues or parsing errors.

Timestamp conversion to multiple time zones using Python's datetime and zoneinfo modules.

Data persistence with CSV appending and automatic header writing if the file is new or empty.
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
    try:
        response = requests.get(url)
        data = response.json()
        lat = float(data["iss_position"]["latitude"])
        lon = float(data["iss_position"]["longitude"])
        timestamp = int(data["timestamp"])
        return lat, lon, timestamp

    except (requests.exceptions.RequestException, ValueError) as e:
        print(f"Error fetching or parsing ISS data: {e}")
        return None, None, None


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


# Main appication
if __name__ == "__main__":
    # Fetch the ISS location data
    lat, lon, timestamp = fetch_current_position(URL)
    # Extract date, time from timestamp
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
