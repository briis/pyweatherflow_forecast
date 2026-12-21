"""System Wide constants for WeatherFlow Forecast Wrapper."""
from __future__ import annotations

CACHE_MINUTES = 30

FORECAST_TYPE_DAILY = 0
FORECAST_TYPE_HOURLY = 1

WEATHERFLOW_BASE_URL = "https://swd.weatherflow.com/swd/rest"
WEATHERFLOW_DEVICE_URL = f"{WEATHERFLOW_BASE_URL}/observations/device/"
WEATHERFLOW_FORECAST_URL = f"{WEATHERFLOW_BASE_URL}/better_forecast?station_id="
WEATHERFLOW_SENSOR_URL = f"{WEATHERFLOW_BASE_URL}/observations/station/"
WEATHERFLOW_STATION_URL = f"{WEATHERFLOW_BASE_URL}/stations/"
WEATHERFLOW_STATS_URL = f"{WEATHERFLOW_BASE_URL}/stats/station/"

# Field positions in a stats_day / stats_month / stats_year row from the stats endpoint
STATS_DATE = 0
STATS_TEMP_HIGH = 5
STATS_TEMP_LOW = 6
STATS_SOLAR_RADIATION_AVG = 16
STATS_RECORD_COUNT = 26
STATS_PRECIP_ACCUM = 28
STATS_PRECIP_ACCUM_FINAL = 29
STATS_PRECIP_MINUTES = 30
STATS_PRECIP_MINUTES_FINAL = 31

ICON_LIST = {
    "clear-day": "sunny",
    "clear-night": "clear-night",
    "cloudy": "cloudy",
    "foggy": "fog",
    "partly-cloudy-day": "partlycloudy",
    "partly-cloudy-night": "partlycloudy",
    "possibly-rainy-day": "rainy",
    "possibly-rainy-night": "rainy",
    "possibly-sleet-day": "snowy-rainy",
    "possibly-sleet-night": "snowy-rainy",
    "possibly-snow-day": "snowy",
    "possibly-snow-night": "snowy",
    "possibly-thunderstorm-day": "lightning-rainy",
    "possibly-thunderstorm-night": "lightning-rainy",
    "rainy": "rainy",
    "sleet": "snowy-rainy",
    "snow": "snowy",
    "thunderstorm": "lightning",
    "windy": "windy"
}
