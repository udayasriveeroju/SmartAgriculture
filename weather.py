from flask import Blueprint, render_template, request, session, flash

from extensions import db
from models import WeatherRecord
from routes.utils import login_required
from services.weather_service import generate_weather_advisory
from services.alert_service import create_alert

weather_bp = Blueprint("weather", __name__)


@weather_bp.route("/weather-advisory", methods=["GET", "POST"])
@login_required
def weather_advisory():
    user_id = session["user_id"]
    result = None

    if request.method == "POST":
        try:
            temperature = float(request.form.get("temperature")) if request.form.get("temperature") else None
            humidity = float(request.form.get("humidity")) if request.form.get("humidity") else None
        except ValueError:
            flash("Please enter valid numeric values for temperature and humidity.", "error")
            return render_template("weather.html", result=None)

        rainfall_condition = request.form.get("rainfall_condition", "")
        forecast = request.form.get("forecast", "").strip()

        advisory_data = generate_weather_advisory(temperature, humidity, rainfall_condition, forecast)

        record = WeatherRecord(
            user_id=user_id,
            temperature=temperature,
            humidity=humidity,
            rainfall_condition=rainfall_condition,
            forecast=forecast,
            advisory=advisory_data["advisory"],
        )
        db.session.add(record)
        db.session.commit()

        if advisory_data["is_alert"]:
            create_alert(user_id, category="weather", severity="medium", message=f"Weather alert: {advisory_data['advisory']}")

        result = advisory_data

    return render_template("weather.html", result=result)
