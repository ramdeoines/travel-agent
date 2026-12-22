import requests


def get_weather(city: str, days: int = 3) -> dict:
    """Get the daily weather forecast for a city.

    Args:
        city: City name, for example Tokyo
        days: Number of days to forecast, from 1 to 16
    """
    # 1. Turn the city name into coordinates
    geo = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name": city, "count": 1},
        timeout=10,
    ).json()

    if "results" not in geo:
        return {"error": f"City not found: {city}"}

    place = geo["results"][0]

    # 2. Get the forecast for those coordinates
    forecast = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": place["latitude"],
            "longitude": place["longitude"],
            "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max",
            "timezone": "auto",
            "forecast_days": days,
        },
        timeout=10,
    ).json()

    daily = forecast["daily"]
    forecast_by_day = []

    for i in range(len(daily["time"])):
        forecast_by_day.append(
            {
                "date": daily["time"][i],
                "max_temp_c": daily["temperature_2m_max"][i],
                "min_temp_c": daily["temperature_2m_min"][i],
                "rain_chance_percent": daily["precipitation_probability_max"][i],
            }
        )

    return {
        "city": place["name"],
        "country": place.get("country"),
        "forecast": forecast_by_day,
    }


if __name__ == "__main__":
    print(get_weather("Tokyo"))