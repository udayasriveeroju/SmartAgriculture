from flask import Blueprint, render_template, request, session, flash

from extensions import db
from models import IrrigationRecord
from routes.utils import login_required
from services.irrigation_service import generate_irrigation_advice

irrigation_bp = Blueprint("irrigation", __name__)


@irrigation_bp.route("/irrigation", methods=["GET", "POST"])
@login_required
def irrigation():
    user_id = session["user_id"]
    result = None

    if request.method == "POST":
        try:
            soil_moisture = float(request.form.get("soil_moisture") or 0)
        except ValueError:
            flash("Please enter a valid soil moisture value.", "error")
            return render_template("irrigation.html", result=None)

        rainfall_expected = request.form.get("rainfall_expected", "no")
        crop_stage = request.form.get("crop_stage", "").strip()

        advice = generate_irrigation_advice(soil_moisture, rainfall_expected, crop_stage)

        record = IrrigationRecord(
            user_id=user_id,
            soil_moisture=soil_moisture,
            rainfall_expected=rainfall_expected,
            crop_stage=crop_stage,
            recommendation=advice,
        )
        db.session.add(record)
        db.session.commit()

        result = advice

    return render_template("irrigation.html", result=result)
