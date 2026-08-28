"""
Weather-based recommendation engine.

Currently reads manually entered weather values. The logic is kept
isolated in this function so a real weather API (e.g. OpenWeatherMap)
can be integrated later by simply replacing how `temperature`,
`humidity`, `rainfall_condition`, and `forecast` are obtained - this
function's signature and behaviour would stay the same.
"""


def generate_weather_advisory(temperature, humidity, rainfall_condition, forecast):
    advisory = []
    is_alert = False

    if rainfall_condition and rainfall_condition.lower() == "heavy":
        advisory.append("Heavy rainfall expected. Avoid unnecessary irrigation and ensure proper field drainage.")
    elif rainfall_condition and rainfall_condition.lower() == "light":
        advisory.append("Light rainfall expected. Irrigation needs may be reduced.")
    elif rainfall_condition and rainfall_condition.lower() == "none":
        advisory.append("No rainfall expected. Plan irrigation according to soil moisture.")

    if temperature is not None:
        if temperature >= 35:
            advisory.append("High temperature. Monitor soil moisture closely and ensure sufficient watering.")
        elif temperature <= 10:
            advisory.append("Low temperature. Protect sensitive crops from possible cold stress.")

    if humidity is not None:
        if humidity >= 80:
            advisory.append("High humidity detected. Increased risk of fungal disease - monitor crops closely.")
            is_alert = True
        elif humidity <= 30:
            advisory.append("Low humidity. Crops may need more frequent watering.")

    if forecast:
        advisory.append(f"Forecast note: {forecast}")

    if not advisory:
        advisory.append("No specific concerns based on the given weather data. Continue normal farm activities.")

    return {
        "advisory": " ".join(advisory),
        "is_alert": is_alert,
    }
