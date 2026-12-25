import streamlit as st
import pandas as pd

# Page Title
st.title("📊 West Bengal Cities Weather & AQI Dashboard")
st.write("Interactive Data Science dashboard using Python, Pandas & Streamlit!")

# 1. Create a Sample Dataset using Pandas
data = {
    "City": ["Asansol", "Durgapur", "Kolkata", "Siliguri", "Kharagpur", "Bardhaman"],
    "Temperature (°C)": [24, 25, 27, 19, 26, 25],
    "Humidity (%)": [55, 52, 68, 72, 60, 58],
    "Air Quality Index (AQI)": [145, 152, 168, 85, 110, 125]
}

df = pd.DataFrame(data)

# 2. Interactive Filter (Multiselect)
st.subheader("🔍 Filter Cities")
selected_cities = st.multiselect(
    "Select cities to compare:",
    options=df["City"].tolist(),
    default=df["City"].tolist()
)

# Filter the DataFrame based on user selection
filtered_df = df[df["City"].isin(selected_cities)]

# 3. Show Data Table
st.subheader("📋 City Data Table")
st.dataframe(filtered_df, use_container_width=True)

# 4. Interactive Charts (Bar Chart & Line Chart)
if not filtered_df.empty:
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🌡️ Temperature Comparison")
        st.bar_chart(filtered_df.set_index("City")["Temperature (°C)"])
        
    with col2:
        st.subheader("🌫️ Air Quality Index (AQI)")
        st.line_chart(filtered_df.set_index("City")["Air Quality Index (AQI)"])
else:
    st.warning("Please select at least one city from the filter above!")
