from dataclasses import dataclass
from typing import List

@dataclass
class Refer:
    # Data sources, might be empty
    sources: List[str]
    # Data license, might be empty
    license: List[str]


@dataclass
class Location:
    # Location/city name
    name: str
    # Location/city ID
    id: str
    # Latitude of the location/city
    lat: str
    # Longitude of the location/city
    lon: str
    # Name of the parent administrative division
    adm2: str
    # Name of the first-level administrative region
    adm1: str
    # Country name of the location/city
    country: str
    # Timezone of the location/city
    tz: str
    # UTC offset in hours
    utcOffset: str
    # Is daylight saving time in effect. 1 = DST active, 0 = DST inactive
    isDst: str
    # Type/attribute of the location/city
    type: str
    # Location ranking score
    rank: str
    # Weather forecast web page link for embedding
    fxLink: str


@dataclass
class CityLookupResponse:
    # Response status code
    code: str
    # List of found locations
    location: List[Location]
    # Data source and license information
    refer: Refer


@dataclass
class CurrentWeather:
    # Observation time
    obsTime: str
    # Temperature, default unit: Celsius
    temp: str
    # Feels like temperature, default unit: Celsius
    feelsLike: str
    # Weather condition icon code
    icon: str
    # Weather condition text description (cloudy, sunny, rainy, snowy, etc.)
    text: str
    # Wind direction in 360 degrees
    wind360: str
    # Wind direction
    windDir: str
    # Wind scale
    windScale: str
    # Wind speed, km/h
    windSpeed: str
    # Relative humidity, percentage
    humidity: str
    # Precipitation in the last hour, default unit: mm
    precip: str
    # Atmospheric pressure, default unit: hPa
    pressure: str
    # Visibility, default unit: km
    vis: str
    # Cloud cover, percentage. May be empty
    cloud: str
    # Dew point temperature. May be empty
    dew: str


@dataclass
class CurrentWeatherResponse:
    # Response status code
    code: str
    # API last update time
    updateTime: str
    # Responsive page URL for embedding
    fxLink: str
    # Current weather data
    now: CurrentWeather
    # Data source and license information
    refer: Refer
