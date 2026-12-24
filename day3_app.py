import streamlit as st
import requests

# App Title and Subtitle
st.title("🌦️ Live Weather Checker App")
st.write("Enter any city name below to get real-time weather updates!")

# User Input Box
city = st.text_input("City Name", "Asansol")

# Action Button
if st.button("Check Weather"):
    if city:
        weather_domain = "wttr." + "in"
        url = f"https://{weather_domain}/{city}?format=3"
        response = requests.get(url)
        
        if response.status_code == 200:
            st.success(f"Current Weather: {response.text}")
        else:
            st.error("Could not fetch weather data. Please try again.")
    else:
        st.warning("Please enter a city name first!")
