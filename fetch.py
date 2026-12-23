import json
from datetime import date, timedelta

import requests

from decorators import retry, timer

API_URL = "https://api.open-meteo.com/v1/forecast"
CITIES = {
    "London": (51.51, -0.13),
    "New York": (40.71, -74.01),
    "Tokyo": (35.68, 139.69),
    "Cairo": (30.04, 31.24),
    "Sydney": (-33.87, 151.21),
}


@retry(times=3, delay=2, exceptions=(requests.RequestException,))
def request_weather(latitude, longitude, days=30):
    yesterday = date.today() - timedelta(days=1)
    response = requests.get(API_URL, params={
        "latitude": latitude,
        "longitude": longitude,
        "start_date": (yesterday - timedelta(days=days - 1)).isoformat(),
        "end_date": yesterday.isoformat(),
        "daily": "temperature_2m_mean,rain_sum",
        "timezone": "auto",
    }, timeout=15)
    response.raise_for_status()
    return response.json()


@timer
def fetch_city(city, data_dir):
    payload = request_weather(*CITIES[city])
    daily = payload["daily"]
    days = [
        {"date": d, "temperature_c": t, "rain_mm": r}
        for d, t, r in zip(daily["time"], daily["temperature_2m_mean"], daily["rain_sum"])
    ]
    path = data_dir / f"{city.lower().replace(' ', '_')}.json"
    path.write_text(json.dumps({"city": city, "days": days}, indent=2))
    return path
