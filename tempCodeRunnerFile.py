import requests

# ১. ফ্রি পাবলিক API থেকে র‍্যান্ডম জোক (Joke) আনা
print("--- ১. API থেকে ডেটা আনা হচ্ছে ---")
url = "https://appspot.com"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    print(f"Setup: {data['setup']}")
    print(f"Punchline: {data['punchline']}\n")
else:
    print("API থেকে ডেটা আনতে সমস্যা হয়েছে!\n")

# ২. আসানসোলের লাইভ আবহাওয়া (Weather) দেখা
print("--- ২. লাইভ আবহাওয়া তথ্য ---")
city = "Asansol"
weather_url = f"https://wttr.in{city}?format=3"
weather_response = requests.get(weather_url)

if weather_response.status_code == 200:
    print(f"আজকের আবহাওয়া: {weather_response.text}")