from flask import Blueprint, render_template, session, redirect, url_for

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def home():
    if "user_id" in session:
        return redirect(url_for("dashboard.dashboard"))
    return render_template("home.html")


@main_bp.route("/set-language/<lang>")
def set_language(lang):
    from flask import session as flask_session
    if lang in ("en", "te"):
        flask_session["lang"] = lang
    from flask import request
    referrer = request.referrer or url_for("main.home")
    return redirect(referrer)
