from flask import Blueprint, render_template, request, session, flash, redirect, url_for

from extensions import db
from models import User
from routes.utils import login_required

profile_bp = Blueprint("profile", __name__)


@profile_bp.route("/profile", methods=["GET", "POST"])
@login_required
def profile():
    user = User.query.get(session["user_id"])

    if request.method == "POST":
        user.full_name = request.form.get("full_name", user.full_name).strip()
        user.farm_location = request.form.get("farm_location", user.farm_location).strip()
        lang = request.form.get("preferred_language", user.preferred_language)
        if lang in ("en", "te"):
            user.preferred_language = lang
            session["lang"] = lang

        db.session.commit()
        session["full_name"] = user.full_name
        flash("Profile updated successfully.", "success")
        return redirect(url_for("profile.profile"))

    return render_template("profile.html", user=user)
