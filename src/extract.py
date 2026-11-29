import json
import requests
from pathlib import Path

def extract_weather(latitude, longitude):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
        "timezone": "GMT"
    }
    response = requests.get(url, params=params, timeout=30)
    print(response.status_code)
    response.raise_for_status()

    data = response.json()
    return data



def save_raw_data(data, city):
    observation_timestamp = data["current"]["time"]
    formatted_timestamp = observation_timestamp.replace(":", "-")

    filename = f"{city.lower()}_weather_{formatted_timestamp}.json"

    raw_directory = Path("data/raw")
    raw_directory.mkdir(parents=True, exist_ok=True)

    file_path = raw_directory / filename

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)
    print(f"Data saved to {file_path}")

cities = [
    {
        "city": "London",
        "latitude": 51.5072,
        "longitude": -0.1276
    },
    {
        "city": "Manchester",
        "latitude": 53.4808,
        "longitude": -2.2426
    },
    {
        "city": "Birmingham",
        "latitude": 52.4862,
        "longitude": -1.8904
    },
    {
        "city": "Edinburgh",
        "latitude": 55.9533,
        "longitude": -3.1883
    },
    {
        "city": "Cardiff",
        "latitude": 51.4816,
        "longitude": -3.1791
    }
]

for location in cities:
    city = location["city"]
    latitude = location["latitude"]
    longitude = location["longitude"]

    print(f"Extracting weather data for {city}")

    data = extract_weather(latitude, longitude)
    save_raw_data(data, city)