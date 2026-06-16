"""
WeatherLog — a small Flask web app that looks up live weather for any city.

Data source: Open-Meteo (https://open-meteo.com), a free weather API that
requires no API key, which makes this project easy to run for anyone who
clones it.
"""

from flask import Flask, render_template, jsonify, request
import requests

app = Flask(__name__)

GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

# WMO weather codes -> human readable description.
# Reference: https://open-meteo.com/en/docs
WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Freezing fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snow",
    73: "Moderate snow",
    75: "Heavy snow",
    80: "Rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    95: "Thunderstorm",
    96: "Thunderstorm with hail",
    99: "Thunderstorm with heavy hail",
}


def describe_weather(code):
    """Turn a WMO weather code into a short human-readable label."""
    return WEATHER_CODES.get(code, "Unknown conditions")


def icon_group(code):
    """Map a WMO weather code to one of the icon categories the frontend draws."""
    if code == 0:
        return "clear"
    if code in (1, 2):
        return "partly-cloudy"
    if code == 3:
        return "cloudy"
    if code in (45, 48):
        return "fog"
    if code in (51, 53, 55, 61, 63, 65, 80, 81, 82):
        return "rain"
    if code in (71, 73, 75):
        return "snow"
    if code in (95, 96, 99):
        return "storm"
    return "cloudy"


@app.route("/")
def home():
    """Render the single-page app shell."""
    return render_template("index.html")


@app.route("/api/weather")
def weather():
    """Look up a city, then return its current weather as JSON."""
    city = request.args.get("city", "").strip()
    if not city:
        return jsonify({"error": "Please type a city name."}), 400

    geo_response = requests.get(
        GEOCODE_URL,
        params={"name": city, "count": 1, "language": "en"},
        timeout=10,
    )
    geo_data = geo_response.json()
    results = geo_data.get("results")
    if not results:
        return jsonify({"error": f'No place found named "{city}".'}), 404

    place = results[0]
    latitude = place["latitude"]
    longitude = place["longitude"]
    location_label = ", ".join(
        part for part in [place.get("name"), place.get("country")] if part
    )

    forecast_response = requests.get(
        FORECAST_URL,
        params={
            "latitude": latitude,
            "longitude": longitude,
            "current": (
                "temperature_2m,relative_humidity_2m,apparent_temperature,"
                "wind_speed_10m,wind_direction_10m,pressure_msl,weather_code"
            ),
            "timezone": "auto",
        },
        timeout=10,
    )
    forecast_data = forecast_response.json()
    current = forecast_data.get("current", {})
    code = current.get("weather_code", 0)

    return jsonify(
        {
            "location": location_label,
            "temperature": round(current.get("temperature_2m", 0)),
            "feels_like": round(current.get("apparent_temperature", 0)),
            "humidity": current.get("relative_humidity_2m"),
            "wind_speed": current.get("wind_speed_10m"),
            "wind_direction": current.get("wind_direction_10m"),
            "pressure": current.get("pressure_msl"),
            "condition": describe_weather(code),
            "icon": icon_group(code),
            "time": current.get("time"),
        }
    )


if __name__ == "__main__":
    app.run(debug=True)
