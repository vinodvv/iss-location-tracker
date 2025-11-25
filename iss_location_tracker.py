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

# Print header
print("ISS Location Tracker")
print("=====================\n")


# Define the API URL
# (Open Notify ISS location API endpoint)
URL = "http://api.open-notify.org/iss-now.json"

# Make the API request
# (use requests.get() to fetch data from the URL)
response = requests.get(URL)

# Convert response to JSON format
# (use .json() method to parse the response)
data = response.json()

# Extract the ISS position data
# (access the "iss_position" key from the data)
position = data["iss_position"]

# Get latitude from position
lat = position["latitude"]

# Get longitude from position
lon = position["longitude"]

# Display the results
print("Fetching current ISS location...\n")
print("International Space Station Position:")
print("-------------------------------------\n")
print(f"ISS Latitude: {lat}")
print(f"ISS Longitude: {lon}\n")
print("Location retrieved successfully!")
