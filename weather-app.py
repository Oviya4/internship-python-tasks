import os
from datetime import datetime
from dotenv import load_dotenv
import requests

load_dotenv()

CURRENT_WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"


def get_api_key() -> str:
    api_key = os.getenv("OPENWEATHER_API_KEY", "").strip()
    if not api_key:
        raise ValueError(
            "OPENWEATHER_API_KEY is missing. Add it to your .env file or environment variables."
        )
    return api_key


def fetch_json(url: str, params: dict) -> dict:
    try:
        response = requests.get(url, params=params, timeout=10)
    except requests.ConnectionError as exc:
        raise RuntimeError("Network error: Could not connect to OpenWeather.") from exc
    except requests.Timeout as exc:
        raise RuntimeError("Request timed out while contacting OpenWeather.") from exc
    except requests.RequestException as exc:
        raise RuntimeError(f"Network request failed: {exc}") from exc

    if response.status_code == 401:
        raise RuntimeError("Invalid API key (401). Check your OPENWEATHER_API_KEY.")
    if response.status_code == 404:
        raise RuntimeError("City not found (404). Please check the city name and try again.")
    if response.status_code >= 500:
        raise RuntimeError(f"OpenWeather server error ({response.status_code}). Try again later.")
    if not response.ok:
        raise RuntimeError(f"API error ({response.status_code}): {response.text}")

    try:
        return response.json()
    except ValueError as exc:
        raise RuntimeError("Invalid JSON response received from OpenWeather.") from exc


def display_weather(city: str) -> None:
    api_key = get_api_key()
    params = {"q": city, "appid": api_key, "units": "metric"}

    current = fetch_json(CURRENT_WEATHER_URL, params)
    forecast = fetch_json(FORECAST_URL, params)

    city_name = current.get("name", city)
    country = current.get("sys", {}).get("country", "")
    main_data = current.get("main", {})
    weather_list = current.get("weather", [])

    temp = main_data.get("temp")
    feels_like = main_data.get("feels_like")
    humidity = main_data.get("humidity")
    description = weather_list[0].get("description", "N/A").title() if weather_list else "N/A"

    print("\n" + "=" * 45)
    print(f"Weather in {city_name}, {country}".rstrip(", "))
    print("=" * 45)
    print(f"Condition   : {description}")
    print(f"Temperature : {temp} C (Feels like {feels_like} C)")
    print(f"Humidity    : {humidity}%")
    print("\nUpcoming Forecast (Next ~24 hrs):")

    items = forecast.get("list", [])[:4]
    if not items:
        print("  No forecast data available.")
    else:
        for entry in items:
            dt_txt = entry.get("dt_txt", "")
            try:
                label = datetime.strptime(dt_txt, "%Y-%m-%d %H:%M:%S").strftime("%a %I:%M %p")
            except ValueError:
                label = dt_txt
            f_temp = entry.get("main", {}).get("temp")
            f_desc_list = entry.get("weather", [])
            f_desc = f_desc_list[0].get("description", "").title() if f_desc_list else ""
            print(f"  - {label}: {f_temp} C | {f_desc}")
    print("=" * 45 + "\n")


def main() -> None:
    print("Live Weather App (OpenWeather API)")
    while True:
        city = input("Enter city name (or 'q' to quit): ").strip()
        if city.lower() in {"q", "quit", "exit"}:
            print("Goodbye!")
            break
        if not city:
            print("Please enter a valid city name.")
            continue
        try:
            display_weather(city)
        except (ValueError, RuntimeError) as err:
            print(f"Error: {err}\n")


if __name__ == "__main__":
    main()