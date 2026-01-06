import json
import os
from types import SimpleNamespace

import requests
from langchain.tools import tool

from tools.qweather.jwt_utils import get_jwt
from tools.qweather.types import CurrentWeatherResponse

LOOK_UP_CITY_PATH = "/geo/v2/city/lookup"
CURRENT_WEATHER_PATH = "/v7/weather/now"


def get_city_location(city, superior_adm):
    jwt = get_jwt()
    api_host = os.getenv("QWEATHER_API_HOST")

    headers = {
        "Authorization": f"Bearer {jwt}"
    }

    payload = {
        "location": city,
        "adm": superior_adm,
        "lang": "en"
    }

    response = requests.get(f"https://{api_host}{LOOK_UP_CITY_PATH}", params=payload, headers=headers)

    if response.status_code == 200:
        resp_body = json.loads(response.text, object_hook=lambda d: SimpleNamespace(**d))
        return resp_body.location[0]
    else:
        print(f"Failed to get city location, status: {response.status_code}, response text: {response.text}")
        return None


@tool
def get_city_current_weather(city, superior_adm) -> str:
    """Get weather for a given city and superior_administration."""

    location = get_city_location(city, superior_adm)
    if location is None:
        return "Cannot get current weather due to failed to get the city location."

    jwt = get_jwt()
    api_host = os.getenv("QWEATHER_API_HOST")

    headers = {
        "Authorization": f"Bearer {jwt}"
    }

    payload = {
        "location": location.id,
        "lang": "en"
    }

    response = requests.get(f"https://{api_host}{CURRENT_WEATHER_PATH}", params=payload, headers=headers)

    if response.status_code == 200:
        resp_body = json.loads(response.text, object_hook=lambda d: SimpleNamespace(**d))
        now = resp_body.now
        return (f"It's {now.text} in {city}. Current temperature is {now.temp}, feels like {now.feelsLike}. "
                f"Humidity is {now.humidity}. Wind direction is {now.windDir} and scale is {now.windScale}. ")
    else:
        print(f"Failed to get city weather, status: {response.status_code}, response text: {response.text}")
        return "Cannot get current weather due to api call failed."
