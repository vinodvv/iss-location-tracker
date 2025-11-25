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

#---------------------------------------------
# THE CODE SKELETON

# Import the requests library


# Print header



# Define the API URL
# (Open Notify ISS location API endpoint)


# Make the API request
# (use requests.get() to fetch data from the URL)


# Convert response to JSON format
# (use .json() method to parse the response)


# Extract the ISS position data
# (access the "iss_position" key from the data)


# Get latitude from position


# Get longitude from position


# Display the results