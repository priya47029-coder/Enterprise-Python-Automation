
from datetime import datetime


class WeatherProcessor:
    """Process raw weather API data into readable information."""

    WEATHER_CODES = {
        0: "Clear Sky",
        1: "Mainly Clear",
        2: "Partly Cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing Rime Fog",
        51: "Light Drizzle",
        53: "Moderate Drizzle",
        55: "Heavy Drizzle",
        61: "Light Rain",
        63: "Moderate Rain",
        65: "Heavy Rain",
        71: "Light Snow",
        73: "Moderate Snow",
        75: "Heavy Snow",
        80: "Rain Showers",
        81: "Moderate Rain Showers",
        82: "Heavy Rain Showers",
        95: "Thunderstorm",
        96: "Thunderstorm with Hail",
        99: "Heavy Thunderstorm with Hail"
    }

    @staticmethod
    def process_weather(data):
        """Convert API response into a structured report."""

        if not isinstance(data, dict):
            raise ValueError("Weather data must be a dictionary.")

        if "location" not in data or "current" not in data:
            raise ValueError("Missing required weather information.")

        location = data["location"]
        current = data["current"]
        daily = data.get("daily", {})

        if "temperature_2m" not in current:
            raise ValueError("Current temperature is missing.")

        weather_code = current.get("weather_code", -1)

        processed = {
            "city": location.get("city", "Unknown"),
            "country": location.get("country", "Unknown"),
            "temperature": current["temperature_2m"],
            "feels_like": current.get("apparent_temperature"),
            "humidity": current.get("relative_humidity_2m"),
            "wind_speed": current.get("wind_speed_10m"),
            "precipitation": current.get("precipitation"),
            "condition": WeatherProcessor.WEATHER_CODES.get(
                weather_code, "Unknown"
            ),
            "timezone": data.get("timezone", "Unknown"),
            "report_date": datetime.now().strftime("%d-%m-%Y"),
            "report_time": datetime.now().strftime("%H:%M"),
            "forecast": []
        }

        dates = daily.get("time", [])
        maximums = daily.get("temperature_2m_max", [])
        minimums = daily.get("temperature_2m_min", [])
        codes = daily.get("weather_code", [])
        rain = daily.get("precipitation_probability_max", [])

        for index, date in enumerate(dates):
            processed["forecast"].append({
                "date": date,
                "max_temperature": (
                    maximums[index] if index < len(maximums) else None
                ),
                "min_temperature": (
                    minimums[index] if index < len(minimums) else None
                ),
                "condition": WeatherProcessor.WEATHER_CODES.get(
                    codes[index] if index < len(codes) else -1,
                    "Unknown"
                ),
                "rain_probability": (
                    rain[index] if index < len(rain) else None
                )
            })

        return processed
