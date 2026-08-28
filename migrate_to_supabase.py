"""
SQLite to Supabase (PostgreSQL) Migration Script
------------------------------------------------
Transfers all existing data from your local SQLite database (database/smart_agriculture.db)
to your remote Supabase PostgreSQL database.

Usage:
    python migrate_to_supabase.py
    python migrate_to_supabase.py --target "postgresql://postgres:password@db.xxx.supabase.co:5432/postgres?sslmode=require"
"""
import os
import sys
import argparse
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))


def get_sqlite_uri():
    db_path = os.path.join(BASE_DIR, "database", "smart_agriculture.db")
    return f"sqlite:///{db_path}"


def get_supabase_uri(custom_target=None):
    uri = custom_target or os.environ.get("DATABASE_URL") or os.environ.get("SUPABASE_DB_URL")
    if not uri:
        return None
    if uri.startswith("postgres://"):
        uri = uri.replace("postgres://", "postgresql://", 1)
    return uri


def migrate(target_uri=None):
    sqlite_uri = get_sqlite_uri()
    pg_uri = get_supabase_uri(target_uri)

    if not pg_uri or pg_uri.startswith("sqlite:"):
        print("❌ Error: No Supabase / PostgreSQL connection string found!")
        print("Please configure DATABASE_URL in .env or pass --target <connection_string>")
        print("\nExample:")
        print("  DATABASE_URL=postgresql://postgres:[PASSWORD]@db.[REF].supabase.co:5432/postgres?sslmode=require")
        sys.exit(1)

    sqlite_file = os.path.join(BASE_DIR, "database", "smart_agriculture.db")
    if not os.path.exists(sqlite_file):
        print(f"⚠️ Warning: Local SQLite database '{sqlite_file}' does not exist.")
        print("Nothing to migrate.")
        sys.exit(0)

    print(f"🔄 Starting migration from SQLite ({sqlite_file}) to Supabase PostgreSQL...")

    # Create engines
    sqlite_engine = create_engine(sqlite_uri)
    pg_engine = create_engine(
        pg_uri,
        pool_pre_ping=True,
    )

    # Create the target schema directly so --target works independently of .env.
    from extensions import db
    import models

    db.metadata.create_all(pg_engine)

    tables = [
        ("users", models.User),
        ("crop_records", models.CropRecord),
        ("disease_predictions", models.DiseasePrediction),
        ("soil_records", models.SoilRecord),
        ("weather_records", models.WeatherRecord),
        ("irrigation_records", models.IrrigationRecord),
        ("alerts", models.Alert),
    ]

    SqliteSession = sessionmaker(bind=sqlite_engine)
    PgSession = sessionmaker(bind=pg_engine)

    sqlite_session = SqliteSession()
    pg_session = PgSession()

    try:
        for table_name, model_class in tables:
            rows = sqlite_session.query(model_class).all()
            print(f"📦 Migrating table '{table_name}' ({len(rows)} records)...")
            count = 0
            for row in rows:
                sqlite_session.expunge(row)
                pg_session.merge(row)
                count += 1
            pg_session.commit()
            print(f"   ✅ '{table_name}': {count} records copied.")

            # Update PostgreSQL primary key auto-increment sequence
            try:
                with pg_engine.connect() as conn:
                    conn.execute(
                        text(f"SELECT setval(pg_get_serial_sequence('{table_name}', 'id'), COALESCE(MAX(id), 1)) FROM {table_name};")
                    )
                    conn.commit()
            except Exception:
                pass

        print("\n🎉 Migration completed successfully! All SQLite records have been copied to Supabase.")

    except Exception as e:
        pg_session.rollback()
        print(f"\n❌ Migration failed: {e}")
        sys.exit(1)
    finally:
        sqlite_session.close()
        pg_session.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Migrate Smart Agriculture SQLite data to Supabase")
    parser.add_argument("--target", help="Supabase PostgreSQL connection URI", default=None)
    args = parser.parse_args()
    migrate(target_uri=args.target)
