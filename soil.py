from flask import Blueprint, render_template, request, session, flash

from extensions import db
from models import SoilRecord
from routes.utils import login_required
from services.soil_service import analyze_soil
from services.alert_service import create_alert

soil_bp = Blueprint("soil", __name__)


@soil_bp.route("/soil-analysis", methods=["GET", "POST"])
@login_required
def soil_analysis():
    user_id = session["user_id"]
    result = None

    if request.method == "POST":
        try:
            moisture = float(request.form.get("moisture") or 0)
            ph = float(request.form.get("ph") or 0)
            nitrogen = float(request.form.get("nitrogen") or 0)
            phosphorus = float(request.form.get("phosphorus") or 0)
            potassium = float(request.form.get("potassium") or 0)
        except ValueError:
            flash("Please enter valid numeric values for all soil parameters.", "error")
            return render_template("soil.html", result=None)

        analysis = analyze_soil(moisture, ph, nitrogen, phosphorus, potassium)

        record = SoilRecord(
            user_id=user_id,
            soil_moisture=moisture,
            ph_value=ph,
            nitrogen=nitrogen,
            phosphorus=phosphorus,
            potassium=potassium,
            analysis_result=analysis["summary"],
        )
        db.session.add(record)
        db.session.commit()

        if analysis["is_alert"]:
            create_alert(user_id, category="soil", severity="medium", message=f"Soil health alert: {analysis['summary']}")

        result = analysis

    return render_template("soil.html", result=result)
