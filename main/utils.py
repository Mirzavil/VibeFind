# main/utils.py

import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def get_current_weather(city="Dubai", api_key=None):
    """
    Fetches current weather data for the given city using the OpenWeather API.
    """
    if api_key is None:
        api_key = os.environ.get('OPENWEATHER_API_KEY')
        
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }
    response = requests.get(base_url, params=params)
    if response.status_code == 200:
        data = response.json()
        # Extract relevant data: temperature and weather condition
        return {
            "temperature": data["main"]["temp"],
            "condition": data["weather"][0]["main"],
        }
    else:
        return None
