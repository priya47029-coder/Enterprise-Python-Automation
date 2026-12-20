
import requests


class WeatherAPI:
    """Fetch weather information using Open-Meteo API."""

    GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
    WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "EnterpriseWeatherAutomation/1.0"
        })

    def get_coordinates(self, city):
        """Find latitude and longitude of a city."""

        params = {
            "name": city,
            "count": 1,
            "language": "en",
            "format": "json"
        }

        try:
            response = self.session.get(
                self.GEOCODING_URL,
                params=params,
                timeout=15
            )
            response.raise_for_status()

            data = response.json()
            results = data.get("results", [])

            if not results:
                raise ValueError(f"City not found: {city}")

            location = results[0]

            return {
                "city": location["name"],
                "country": location.get("country", "Unknown"),
                "latitude": location["latitude"],
                "longitude": location["longitude"]
            }

        except requests.RequestException as error:
            raise RuntimeError(
                f"Geocoding API request failed: {error}"
            ) from error

    def get_weather(self, city):
        """Fetch current weather and 7-day forecast."""

        location = self.get_coordinates(city)

        params = {
            "latitude": location["latitude"],
            "longitude": location["longitude"],
            "current": (
                "temperature_2m,"
                "relative_humidity_2m,"
                "apparent_temperature,"
                "is_day,"
                "precipitation,"
                "weather_code,"
                "wind_speed_10m"
            ),
            "daily": (
                "weather_code,"
                "temperature_2m_max,"
                "temperature_2m_min,"
                "precipitation_probability_max"
            ),
            "timezone": "auto",
            "forecast_days": 7
        }

        try:
            response = self.session.get(
                self.WEATHER_URL,
                params=params,
                timeout=15
            )
            response.raise_for_status()

            weather_data = response.json()

            return {
                "location": location,
                "current": weather_data["current"],
                "daily": weather_data["daily"],
                "timezone": weather_data.get("timezone", "Unknown"),
                "units": weather_data.get("current_units", {})
            }

        except requests.RequestException as error:
            raise RuntimeError(
                f"Weather API request failed: {error}"
            ) from error

    def close(self):
        """Close the HTTP session."""
        self.session.close()
