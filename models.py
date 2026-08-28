"""
SQLAlchemy models for the Smart Agriculture Advisory System.

Tables:
    users               - farmer accounts
    crop_records        - one row per crop health check-in (used for trend charts)
    disease_predictions - results of leaf image analysis
    soil_records        - soil test submissions + analysis
    weather_records      - weather inputs + generated advisory
    irrigation_records  - irrigation advisory results
    alerts              - pest/disease/weather/soil alerts shown on the dashboard
"""
from datetime import datetime
from extensions import db


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(120), nullable=False)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    farm_location = db.Column(db.String(150))
    preferred_language = db.Column(db.String(5), default="en")  # 'en' or 'te'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    crop_records = db.relationship("CropRecord", backref="user", lazy=True, cascade="all, delete-orphan")
    disease_predictions = db.relationship("DiseasePrediction", backref="user", lazy=True, cascade="all, delete-orphan")
    soil_records = db.relationship("SoilRecord", backref="user", lazy=True, cascade="all, delete-orphan")
    weather_records = db.relationship("WeatherRecord", backref="user", lazy=True, cascade="all, delete-orphan")
    irrigation_records = db.relationship("IrrigationRecord", backref="user", lazy=True, cascade="all, delete-orphan")
    alerts = db.relationship("Alert", backref="user", lazy=True, cascade="all, delete-orphan")


class CropRecord(db.Model):
    """A periodic crop health check-in used to plot health trends over time."""
    __tablename__ = "crop_records"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    crop_name = db.Column(db.String(80), nullable=False)
    health_status = db.Column(db.String(20), nullable=False)  # Good / Moderate / Poor
    notes = db.Column(db.String(255))
    recorded_at = db.Column(db.DateTime, default=datetime.utcnow)


class DiseasePrediction(db.Model):
    __tablename__ = "disease_predictions"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    crop_name = db.Column(db.String(80), nullable=False)
    image_filename = db.Column(db.String(255), nullable=False)
    predicted_label = db.Column(db.String(120), nullable=False)
    confidence = db.Column(db.Float, nullable=False)
    recommendation = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class SoilRecord(db.Model):
    __tablename__ = "soil_records"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    soil_moisture = db.Column(db.Float)
    ph_value = db.Column(db.Float)
    nitrogen = db.Column(db.Float)
    phosphorus = db.Column(db.Float)
    potassium = db.Column(db.Float)
    analysis_result = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class WeatherRecord(db.Model):
    __tablename__ = "weather_records"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    temperature = db.Column(db.Float)
    humidity = db.Column(db.Float)
    rainfall_condition = db.Column(db.String(50))
    forecast = db.Column(db.String(100))
    advisory = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class IrrigationRecord(db.Model):
    __tablename__ = "irrigation_records"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    soil_moisture = db.Column(db.Float)
    rainfall_expected = db.Column(db.String(10))  # 'yes' / 'no'
    crop_stage = db.Column(db.String(50))
    recommendation = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Alert(db.Model):
    __tablename__ = "alerts"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    category = db.Column(db.String(30), nullable=False)  # disease / weather / soil
    severity = db.Column(db.String(10), default="medium")  # low / medium / high
    message = db.Column(db.Text, nullable=False)
    is_read = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
