import os
from flask import Blueprint, render_template, request, session, current_app, flash, redirect, url_for

from extensions import db
from models import DiseasePrediction, CropRecord, Alert
from routes.utils import login_required
from services.disease_service import allowed_file, save_uploaded_image, analyze_leaf_image
from services.alert_service import create_alert

disease_bp = Blueprint("disease", __name__)


@disease_bp.route("/disease-detection", methods=["GET", "POST"])
@login_required
def disease_detection():
    user_id = session["user_id"]
    result = None

    if request.method == "POST":
        crop_name = request.form.get("crop_name", "").strip() or "Unknown Crop"
        image_file = request.files.get("leaf_image")

        if not image_file or image_file.filename == "":
            flash("Please select a leaf image to upload.", "error")
            return render_template("disease.html", result=None)

        if not allowed_file(image_file.filename, current_app.config["ALLOWED_EXTENSIONS"]):
            flash("Invalid file type. Please upload a PNG or JPG image.", "error")
            return render_template("disease.html", result=None)

        filename = save_uploaded_image(image_file, current_app.config["UPLOAD_FOLDER"])
        image_path = os.path.join(current_app.config["UPLOAD_FOLDER"], filename)

        analysis = analyze_leaf_image(image_path)

        if analysis.get("error"):
            flash(analysis["error"], "error")
            return render_template("disease.html", result=None)

        record = DiseasePrediction(
            user_id=user_id,
            crop_name=crop_name,
            image_filename=filename,
            predicted_label=analysis["label"],
            confidence=analysis["confidence"],
            recommendation=analysis["recommendation"],
        )
        db.session.add(record)

        # Log a matching crop health record for trend charts
        health_status = "Good" if analysis["is_healthy"] else (
            "Poor" if analysis["severity"] == "high" else "Moderate"
        )
        db.session.add(CropRecord(user_id=user_id, crop_name=crop_name, health_status=health_status))
        db.session.commit()

        if not analysis["is_healthy"]:
            create_alert(
                user_id,
                category="disease",
                severity=analysis["severity"],
                message=f"Possible {analysis['label']} detected in {crop_name}. {analysis['recommendation']}",
            )

        result = {
            "crop_name": crop_name,
            "image_filename": filename,
            "label": analysis["label"],
            "confidence": round(analysis["confidence"] * 100, 1),
            "description": analysis["description"],
            "recommendation": analysis["recommendation"],
            "is_healthy": analysis["is_healthy"],
            "severity": analysis["severity"],
        }

    return render_template("disease.html", result=result)
