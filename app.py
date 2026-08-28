"""
Smart Agriculture: Crop Disease and Farm Advisory System
-----------------------------------------------------------
Main Flask application entry point.

Run with:  python app.py
Then open: http://127.0.0.1:5000
"""
from flask import Flask, session

from config import Config
from extensions import db
from translations import get_translator


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

    db.init_app(app)

    # Register blueprints
    from routes.main import main_bp
    from routes.auth import auth_bp
    from routes.dashboard import dashboard_bp
    from routes.disease import disease_bp
    from routes.soil import soil_bp
    from routes.weather import weather_bp
    from routes.irrigation import irrigation_bp
    from routes.history import history_bp
    from routes.alerts import alerts_bp
    from routes.profile import profile_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(disease_bp)
    app.register_blueprint(soil_bp)
    app.register_blueprint(weather_bp)
    app.register_blueprint(irrigation_bp)
    app.register_blueprint(history_bp)
    app.register_blueprint(alerts_bp)
    app.register_blueprint(profile_bp)

    # Make translation helper + current language available in every template
    @app.context_processor
    def inject_translator():
        lang = session.get("lang", "en")
        return {"t": get_translator(lang), "current_lang": lang}

    with app.app_context():
        db.create_all()
        _seed_sample_data()

    return app


def _seed_sample_data():
    """Insert a demo farmer account + a few sample records if the DB is empty."""
    from models import User, CropRecord, SoilRecord, WeatherRecord, Alert
    from werkzeug.security import generate_password_hash
    from datetime import datetime, timedelta

    if User.query.first():
        return  # already seeded

    demo = User(
        full_name="Ramesh Farmer",
        username="demo",
        email="demo@smartagri.local",
        password_hash=generate_password_hash("demo1234"),
        farm_location="Tekkali, Andhra Pradesh",
    )
    db.session.add(demo)
    db.session.commit()

    # Sample crop health history (Week 1 - Good, Week 2 - Moderate, Week 3 - Poor)
    statuses = ["Good", "Good", "Moderate", "Moderate", "Poor"]
    for i, status in enumerate(statuses):
        record = CropRecord(
            user_id=demo.id,
            crop_name="Tomato",
            health_status=status,
            recorded_at=datetime.utcnow() - timedelta(days=(len(statuses) - i) * 7),
        )
        db.session.add(record)

    db.session.add(SoilRecord(
        user_id=demo.id, soil_moisture=42, ph_value=6.5,
        nitrogen=55, phosphorus=30, potassium=35,
        analysis_result="Soil parameters are within a generally healthy range.",
    ))

    db.session.add(WeatherRecord(
        user_id=demo.id, temperature=32, humidity=68,
        rainfall_condition="light", forecast="Partly cloudy",
        advisory="Light rainfall expected. Irrigation needs may be reduced.",
    ))

    db.session.add(Alert(
        user_id=demo.id, category="weather", severity="low",
        message="Sample alert: Monitor crops during the upcoming humid week.",
    ))

    db.session.commit()


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
