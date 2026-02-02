
import requests
from datetime import datetime

API_KEY = "7b2d12cb1e30dfab954bd54b4f2185f5"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        data = response.json()

        if response.status_code != 200:
            return {"error": data.get("message", "Unknown error")}

        sunrise_ts = data.get("sys", {}).get("sunrise")
        sunset_ts = data.get("sys", {}).get("sunset")

        return {
            "city": data.get("name", "N/A"),
            "country": data.get("sys", {}).get("country", "N/A"),
            "temp": data.get("main", {}).get("temp", "N/A"),
            "feels_like": data.get("main", {}).get("feels_like", "N/A"),
            "humidity": data.get("main", {}).get("humidity", "N/A"),
            "description": data.get("weather", [{}])[0]
                .get("description", "N/A").title(),
            "wind": data.get("wind", {}).get("speed", "N/A"),
            "sunrise": datetime.fromtimestamp(sunrise_ts) if sunrise_ts else None,
            "sunset": datetime.fromtimestamp(sunset_ts) if sunset_ts else None
        }

    except Exception as e:
        return {"error": str(e)}


def display_weather(weather):
    print("\n" + "=" * 40)
    if "error" in weather:
        print(f"Error: {weather['error']}")
    else:
        print(f"Weather in {weather['city']}, {weather['country']}")
        print(f"Temperature: {weather['temp']}°C")
        print(f"Feels like: {weather['feels_like']}°C")
        print(f"Humidity: {weather['humidity']}%")
        print(f"Wind Speed: {weather['wind']} m/s")
        print(f"Condition: {weather['description']}")
        print(
            f"Sunrise: {weather['sunrise'].strftime('%H:%M') if weather['sunrise'] else 'N/A'}"
        )
        print(
            f"Sunset: {weather['sunset'].strftime('%H:%M') if weather['sunset'] else 'N/A'}"
        )
    print("=" * 40)


# --- Main Program ---
city = input("Enter city name: ")
weather = get_weather(city)
display_weather(weather)
