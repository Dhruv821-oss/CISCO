from src.utils import extract_place

def test_weather_prompt():
    assert extract_place("What is the weather in Lucknow?") == "Lucknow"

def test_weather_in_city():
    assert extract_place("weather in Tokyo") == "Tokyo"

def test_unrecognized_prompt():
    assert extract_place("Hello there") is None
