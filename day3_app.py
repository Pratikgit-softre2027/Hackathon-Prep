import streamlit as st
import requests

# App Title and Subtitle
st.title("🌦️ Advanced Live Weather App")
st.write("Enter any city name below to get detailed real-time weather updates!")

# User Input Box
city = st.text_input("City Name", "Asansol")

# Action Button
if st.button("Check Weather"):
    if city:
        weather_domain = "wttr." + "in"
        # ?format=j1 ব্যবহার করলে বিস্তারিত সব তথ্য JSON আকারে পাওয়া যায়
        url = f"https://{weather_domain}/{city}?format=j1"
        
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                current = data['current_condition'][0]
                
                # বিস্তারিত তথ্যগুলো বের করা
                temp_c = current['temp_C']
                feels_like = current['FeelsLikeC']
                humidity = current['humidity']
                wind_kmph = current['windspeedKmph']
                condition = current['weatherDesc'][0]['value']
                
                st.subheader(f"📍 Current Weather in {city.title()}: {condition}")
                
                # ৩টি সুন্দর কলামে তথ্যগুলো দেখানো
                col1, col2, col3 = st.columns(3)
                col1.metric("🌡️ Temperature", f"{temp_c} °C", f"Feels like {feels_like} °C")
                col2.metric("💧 Humidity", f"{humidity}%")
                col3.metric("💨 Wind Speed", f"{wind_kmph} km/h")
                
            else:
                st.error("City not found! Please check the spelling and try again.")
        except Exception:
            st.error("Connection error! Please check your internet and try again.")
    else:
        st.warning("Please enter a city name first!")

# --- Feedback and Rating Section ---
st.divider()
st.subheader("⭐ Rate & Give Feedback")
st.write("How was your experience using this app? Let us know!")

# Quick Star Rating inside the app
rating = st.feedback("stars")
if rating is not None:
    st.success(f"Thank you for rating us {rating + 1} out of 5 stars! 🎉")

# Google Form Button for detailed feedback
google_form_link = "https://docs.google.com/forms/d/e/1FAIpQLSd1b1eXfNiSTiyxGyVQEeMfbVlbUpAi6AV6vrVcFpFU7Wgyqw/viewform?usp=dialog"
st.link_button("📝 Write Detailed Feedback", google_form_link)
