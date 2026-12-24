import requests

# 1. Fetch a random joke from a free public API
print("--- 1. Fetching Data from API ---")
domain = "official-joke-api." + "appspot.com"
url = f"https://{domain}/random_joke"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    print(f"Setup: {data['setup']}")
    print(f"Punchline: {data['punchline']}\n")
else:
    print("Failed to fetch data from API!\n")

# 2. Fetch live weather for Asansol
print("--- 2. Live Weather Information ---")
city = "Asansol"
weather_domain = "wttr." + "in"
weather_url = f"https://{weather_domain}/{city}?format=3"
weather_response = requests.get(weather_url)

if weather_response.status_code == 200:
    print(f"Today's Weather: {weather_response.text}")
else:
    print("Failed to fetch weather data!")



