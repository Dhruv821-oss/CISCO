from .config import validate_config
from .weather_api import AccuWeatherClient, WeatherAPIError
from .utils import extract_place

def main():
    try:
        validate_config()
    except RuntimeError as exc:
        print(exc)
        return
    client = AccuWeatherClient()
    print("AccuWeather Assistant. Ask: What is the weather in Lucknow? (type exit to quit)")
    while True:
        try:
            prompt = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if prompt.lower() in {"exit", "quit"}:
            break
        place = extract_place(prompt)
        if not place:
            print("Assistant: I couldn't identify a city. Try 'Weather in Tokyo'.")
            continue
        try:
            result = client.get_weather(place)
            w, loc = result["conditions"], result["location"]
            temp = w.get("Temperature", {}).get("Metric", {})
            feels = w.get("RealFeelTemperature", {}).get("Metric", {})
            wind = w.get("Wind", {}).get("Speed", {}).get("Metric", {})
            print(f'\n{loc.get("LocalizedName")}, {loc.get("Country", {}).get("LocalizedName", "")}')
            print(f'Conditions: {w.get("WeatherText", "N/A")}')
            print(f'Temperature: {temp.get("Value", "N/A")} {temp.get("Unit", "")}')
            print(f'Feels like: {feels.get("Value", "N/A")} {feels.get("Unit", "")}')
            print(f'Humidity: {w.get("RelativeHumidity", "N/A")}%')
            print(f'Wind: {wind.get("Value", "N/A")} {wind.get("Unit", "")}')
        except WeatherAPIError as exc:
            print(f"Assistant: {exc}")

if __name__ == "__main__":
    main()
