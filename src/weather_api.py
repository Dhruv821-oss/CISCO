import requests
from .config import API_BASE_URL, API_KEY, LANGUAGE, REQUEST_TIMEOUT

class WeatherAPIError(Exception):
    pass

class AccuWeatherClient:
    def __init__(self, api_key=API_KEY, session=None):
        self.api_key = api_key
        self.session = session or requests.Session()

    def _get(self, endpoint, params=None):
        if not self.api_key:
            raise WeatherAPIError("AccuWeather API key is not configured.")
        query = dict(params or {})
        query["apikey"] = self.api_key
        try:
            response = self.session.get(
                f"{API_BASE_URL}{endpoint}",
                params=query,
                timeout=REQUEST_TIMEOUT,
            )
            if response.status_code == 401:
                raise WeatherAPIError("Invalid or expired AccuWeather API key.")
            if response.status_code == 403:
                raise WeatherAPIError("AccuWeather denied access. Check subscription and API permissions.")
            if response.status_code == 429:
                raise WeatherAPIError("AccuWeather request limit reached. Try again later.")
            response.raise_for_status()
            return response.json()
        except requests.Timeout as exc:
            raise WeatherAPIError("AccuWeather request timed out.") from exc
        except requests.RequestException as exc:
            raise WeatherAPIError(f"Could not connect to AccuWeather: {exc}") from exc
        except ValueError as exc:
            raise WeatherAPIError("AccuWeather returned an invalid response.") from exc

    def search_location(self, place):
        results = self._get("/locations/v1/cities/search", {"q": place, "language": LANGUAGE})
        if not results:
            raise WeatherAPIError(f"No location found for '{place}'.")
        return results[0]

    def current_conditions(self, location_key):
        results = self._get(f"/currentconditions/v1/{location_key}",
                            {"language": LANGUAGE, "details": "true"})
        if not results:
            raise WeatherAPIError("No current conditions were returned.")
        return results[0]

    def get_weather(self, place):
        location = self.search_location(place)
        return {"location": location, "conditions": self.current_conditions(location["Key"])}
