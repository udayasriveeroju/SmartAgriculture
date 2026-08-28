"""
Shared Flask extension instances.
Kept in a separate module so app.py, models.py, and routes/*
can all import the same `db` object without circular imports.
"""
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
