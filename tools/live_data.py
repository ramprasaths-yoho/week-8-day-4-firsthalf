"""Public weather API integration (Open-Meteo)."""
import json
from urllib.request import urlopen
from urllib.parse import urlencode

TOOL_DESCRIPTION = "Fetch current public weather data for a latitude and longitude."
JSON_SCHEMA = {
    "type": "object", "properties": {
        "latitude": {"type": "number", "minimum": -90, "maximum": 90},
        "longitude": {"type": "number", "minimum": -180, "maximum": 180}},
    "required": ["latitude", "longitude"], "additionalProperties": False
}
RISK_LEVEL = "low"
def fetch_live_data(latitude: float, longitude: float, fetcher=None):
    if not (-90 <= float(latitude) <= 90 and -180 <= float(longitude) <= 180):
        raise ValueError("Coordinates are out of range.")
    params = urlencode({"latitude": latitude, "longitude": longitude, "current": "temperature_2m"})
    url = "https://api.open-meteo.com/v1/forecast?" + params
    if fetcher:
        data = fetcher(url)
    else:
        with urlopen(url, timeout=8) as response:
            data = json.loads(response.read().decode("utf-8"))
    return {"provider": "Open-Meteo", "data": data}
