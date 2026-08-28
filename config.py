import os
from dotenv import load_dotenv

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# Load environment variables from .env file if present
load_dotenv(os.path.join(BASE_DIR, ".env"))


def get_database_uri():
    """
    Resolve the required Supabase PostgreSQL database URI.
    """
    raw_uri = os.environ.get("DATABASE_URL") or os.environ.get("SUPABASE_DB_URL")
    if not raw_uri:
        raise RuntimeError(
            "Supabase is required. Set DATABASE_URL or SUPABASE_DB_URL "
            "to a PostgreSQL connection string."
        )

    # SQLAlchemy 1.4+ and 2.0+ require 'postgresql://' instead of legacy 'postgres://'
    if raw_uri.startswith("postgres://"):
        raw_uri = raw_uri.replace("postgres://", "postgresql://", 1)
    if not raw_uri.startswith("postgresql://"):
        raise RuntimeError("DATABASE_URL must be a PostgreSQL/Supabase connection string.")
    return raw_uri


class Config:
    """Central configuration for the Smart Agriculture app."""

    # Secret key used to sign session cookies.
    SECRET_KEY = os.environ.get("SECRET_KEY", "smart-agri-dev-secret-key-change-me")

    # Database configuration (Supabase PostgreSQL)
    SQLALCHEMY_DATABASE_URI = get_database_uri()
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Engine options: pre-ping ensures healthy connections when using Supabase poolers
    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_pre_ping": True,
        "pool_recycle": 300,
    }

    # Upload settings for crop leaf images
    UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads")
    ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5 MB max upload size
