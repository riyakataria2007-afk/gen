import streamlit as st
import requests

API_KEY = "21c99e1c38f0f79f69e408410945b19d"

st.set_page_config(
    page_title="Weather App",
    page_icon="🌤️",
    layout="centered"
)

st.title("🌤️ Real-Time Weather App")
st.write("Enter a city name to get current weather")

city = st.text_input("Enter City Name")

if st.button("Get Weather"):

    if city:
        url = (
            f"https://api.openweathermap.org/data/2.5/weather"
            f"?q={city}&appid={API_KEY}&units=metric"
        )

        response = requests.get(url)
        data = response.json()

        if response.status_code == 200:

            temp = data["main"]["temp"]
            feels_like = data["main"]["feels_like"]
            humidity = data["main"]["humidity"]
            description = data["weather"][0]["description"]

            st.success(f"Weather in {city}")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Temperature", f"{temp} °C")
                st.metric("Humidity", f"{humidity}%")

            with col2:
                st.metric("Feels Like", f"{feels_like} °C")
                st.write(f"Condition: {description}")

        else:
            st.error(data.get("message", "Something went wrong"))