from flask import Blueprint, render_template, session, jsonify
from sqlalchemy import desc

from models import CropRecord, DiseasePrediction, SoilRecord, WeatherRecord, IrrigationRecord
from routes.utils import login_required

history_bp = Blueprint("history", __name__)

HEALTH_SCORE = {"Good": 3, "Moderate": 2, "Poor": 1}


@history_bp.route("/history")
@login_required
def history():
    user_id = session["user_id"]

    crop_records = CropRecord.query.filter_by(user_id=user_id).order_by(desc(CropRecord.recorded_at)).all()
    disease_records = DiseasePrediction.query.filter_by(user_id=user_id).order_by(desc(DiseasePrediction.created_at)).all()
    soil_records = SoilRecord.query.filter_by(user_id=user_id).order_by(desc(SoilRecord.created_at)).all()
    weather_records = WeatherRecord.query.filter_by(user_id=user_id).order_by(desc(WeatherRecord.created_at)).all()
    irrigation_records = IrrigationRecord.query.filter_by(user_id=user_id).order_by(desc(IrrigationRecord.created_at)).all()

    return render_template(
        "history.html",
        crop_records=crop_records,
        disease_records=disease_records,
        soil_records=soil_records,
        weather_records=weather_records,
        irrigation_records=irrigation_records,
    )


@history_bp.route("/api/crop-health-trend")
@login_required
def crop_health_trend():
    """JSON data for the Chart.js crop health trend line chart."""
    user_id = session["user_id"]
    records = CropRecord.query.filter_by(user_id=user_id).order_by(CropRecord.recorded_at).all()

    labels = [r.recorded_at.strftime("%d %b") for r in records]
    scores = [HEALTH_SCORE.get(r.health_status, 2) for r in records]
    statuses = [r.health_status for r in records]

    return jsonify({"labels": labels, "scores": scores, "statuses": statuses})


@history_bp.route("/api/soil-trend")
@login_required
def soil_trend():
    """JSON data for the Chart.js soil parameter trend chart."""
    user_id = session["user_id"]
    records = SoilRecord.query.filter_by(user_id=user_id).order_by(SoilRecord.created_at).all()

    return jsonify({
        "labels": [r.created_at.strftime("%d %b") for r in records],
        "moisture": [r.soil_moisture for r in records],
        "ph": [r.ph_value for r in records],
        "nitrogen": [r.nitrogen for r in records],
    })
