from flask import Blueprint, render_template, session, redirect, url_for
from sqlalchemy import desc

from extensions import db
from models import Alert
from routes.utils import login_required

alerts_bp = Blueprint("alerts", __name__)


@alerts_bp.route("/alerts")
@login_required
def alerts():
    user_id = session["user_id"]
    all_alerts = Alert.query.filter_by(user_id=user_id).order_by(desc(Alert.created_at)).all()
    return render_template("alerts.html", alerts=all_alerts)


@alerts_bp.route("/alerts/mark-read/<int:alert_id>")
@login_required
def mark_read(alert_id):
    user_id = session["user_id"]
    alert = Alert.query.filter_by(id=alert_id, user_id=user_id).first()
    if alert:
        alert.is_read = True
        db.session.commit()
    return redirect(url_for("alerts.alerts"))
