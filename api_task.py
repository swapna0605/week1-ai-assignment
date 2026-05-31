import requests

# WeatherAPI key
api_key = "ff5f727b0d054e36adb63323263005"

# Get city name from user
city = input("Enter City Name: ")

# API URL
url = f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}"

# Fetch data from API
response = requests.get(url)

# Convert response to JSON
data = response.json()

# Check if city is valid
if "error" not in data:

    print("\n===== LIVE WEATHER REPORT =====")
    print("City       :", data["location"]["name"])
    print("Country    :", data["location"]["country"])
    print("Temperature:", data["current"]["temp_c"], "°C")
    print("Humidity   :", data["current"]["humidity"], "%")
    print("Condition  :", data["current"]["condition"]["text"])
    print("Wind Speed :", data["current"]["wind_kph"], "km/h")

else:
    print("Invalid city name. Please enter a valid city.")