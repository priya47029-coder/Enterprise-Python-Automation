
from weather_automation.processor import WeatherProcessor


def sample_weather_data():
    return {
        "location": {
            "city": "Chennai",
            "country": "India"
        },
        "current": {
            "temperature_2m": 30,
            "apparent_temperature": 34,
            "relative_humidity_2m": 70,
            "wind_speed_10m": 12,
            "precipitation": 0,
            "weather_code": 0
        },
        "daily": {
            "time": ["2026-12-20"],
            "temperature_2m_max": [32],
            "temperature_2m_min": [25],
            "weather_code": [0],
            "precipitation_probability_max": [10]
        },
        "timezone": "Asia/Kolkata",
        "units": {}
    }


def test_process_weather_returns_dictionary():
    result = WeatherProcessor.process_weather(sample_weather_data())

    assert isinstance(result, dict)


def test_process_weather_city():
    result = WeatherProcessor.process_weather(sample_weather_data())

    assert result["city"] == "Chennai"


def test_process_weather_temperature():
    result = WeatherProcessor.process_weather(sample_weather_data())

    assert result["temperature"] == 30

