
from unittest.mock import patch, Mock
from weather_automation.api import WeatherAPI


@patch("weather_automation.api.requests.Session.get")
def test_get_coordinates_success(mock_get):
    mock_response = Mock()
    mock_response.json.return_value = {
        "results": [
            {
                "name": "Chennai",
                "country": "India",
                "latitude": 13.08,
                "longitude": 80.27
            }
        ]
    }
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    api = WeatherAPI()
    result = api.get_coordinates("Chennai")

    assert result["city"] == "Chennai"
    assert result["country"] == "India"
    assert result["latitude"] == 13.08

    api.close()


@patch("weather_automation.api.requests.Session.get")
def test_get_coordinates_city_not_found(mock_get):
    mock_response = Mock()
    mock_response.json.return_value = {}
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    api = WeatherAPI()

    try:
        api.get_coordinates("UnknownCity")
        assert False, "Expected an error for unknown city"
    except ValueError:
        assert True
    finally:
        api.close()

