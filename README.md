# 01 - Weather App

A Python weather assistant powered by AccuWeather, with both terminal and Streamlit web interfaces.

## Setup

1. Create an AccuWeather developer account at https://developer.accuweather.com/ and obtain an API key.
2. Create a virtual environment and install dependencies:
   `python -m venv .venv`
   `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and set `ACCUWEATHER_API_KEY` to your key.
4. Start the web frontend:
   `streamlit run streamlit_app.py`

## Terminal version

`python -m src.main`

## Tests

`pytest -q`

The app performs a city lookup followed by a current-conditions request. API
access and quotas depend on your AccuWeather subscription. Never commit `.env`.
