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

# Define the API URL
# (Open Notify ISS location API endpoint)
URL = "http://api.open-notify.org/iss-now.json"


def fetch_current_position(url):
    """Make API request and fetch ISS position data: Latitude, Longitude"""
    response = requests.get(url)
    data = response.json()
    lat = float(data["iss_position"]["latitude"])
    lon = float(data["iss_position"]["longitude"])
    return lat, lon


def display_results(lat, lon):
    """Display results on terminal"""
    print("ISS Location Tracker")
    print("=====================\n")
    print("Fetching current ISS location...\n")
    print("International Space Station Position:")
    print("-------------------------------------\n")
    print(f"ISS Latitude: {lat}")
    print(f"ISS Longitude: {lon}\n")
    print("Location retrieved successfully!")


if __name__ == "__main__":
    lat, lon = fetch_current_position(URL)
    display_results(lat, lon)
