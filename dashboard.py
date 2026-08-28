from flask import Blueprint, render_template, session
from sqlalchemy import desc

from models import CropRecord, DiseasePrediction, SoilRecord, WeatherRecord, IrrigationRecord, Alert
from routes.utils import login_required

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/dashboard")
@login_required
def dashboard():
    user_id = session["user_id"]

    latest_crop = CropRecord.query.filter_by(user_id=user_id).order_by(desc(CropRecord.recorded_at)).first()
    latest_disease = DiseasePrediction.query.filter_by(user_id=user_id).order_by(desc(DiseasePrediction.created_at)).first()
    latest_soil = SoilRecord.query.filter_by(user_id=user_id).order_by(desc(SoilRecord.created_at)).first()
    latest_weather = WeatherRecord.query.filter_by(user_id=user_id).order_by(desc(WeatherRecord.created_at)).first()
    latest_irrigation = IrrigationRecord.query.filter_by(user_id=user_id).order_by(desc(IrrigationRecord.created_at)).first()

    unread_alerts = Alert.query.filter_by(user_id=user_id, is_read=False).order_by(desc(Alert.created_at)).limit(5).all()
    alert_count = Alert.query.filter_by(user_id=user_id, is_read=False).count()

    total_scans = DiseasePrediction.query.filter_by(user_id=user_id).count()

    return render_template(
        "dashboard.html",
        latest_crop=latest_crop,
        latest_disease=latest_disease,
        latest_soil=latest_soil,
        latest_weather=latest_weather,
        latest_irrigation=latest_irrigation,
        unread_alerts=unread_alerts,
        alert_count=alert_count,
        total_scans=total_scans,
    )
