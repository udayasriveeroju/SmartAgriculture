-- =============================================================================
-- Smart Agriculture Advisory System - Supabase PostgreSQL Schema
-- =============================================================================
-- You can run this script directly in the Supabase SQL Editor:
-- https://supabase.com/dashboard/project/_/sql
-- =============================================================================

-- 1. USERS TABLE
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    full_name VARCHAR(120) NOT NULL,
    username VARCHAR(80) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    farm_location VARCHAR(150),
    preferred_language VARCHAR(5) DEFAULT 'en',
    created_at TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 2. CROP RECORDS TABLE (Health trend check-ins)
CREATE TABLE IF NOT EXISTS crop_records (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    crop_name VARCHAR(80) NOT NULL,
    health_status VARCHAR(20) NOT NULL,
    notes VARCHAR(255),
    recorded_at TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 3. DISEASE PREDICTIONS TABLE (Leaf image ML scans)
CREATE TABLE IF NOT EXISTS disease_predictions (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    crop_name VARCHAR(80) NOT NULL,
    image_filename VARCHAR(255) NOT NULL,
    predicted_label VARCHAR(120) NOT NULL,
    confidence DOUBLE PRECISION NOT NULL,
    recommendation TEXT,
    created_at TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 4. SOIL RECORDS TABLE
CREATE TABLE IF NOT EXISTS soil_records (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    soil_moisture DOUBLE PRECISION,
    ph_value DOUBLE PRECISION,
    nitrogen DOUBLE PRECISION,
    phosphorus DOUBLE PRECISION,
    potassium DOUBLE PRECISION,
    analysis_result TEXT,
    created_at TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 5. WEATHER RECORDS TABLE
CREATE TABLE IF NOT EXISTS weather_records (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    temperature DOUBLE PRECISION,
    humidity DOUBLE PRECISION,
    rainfall_condition VARCHAR(50),
    forecast VARCHAR(100),
    advisory TEXT,
    created_at TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 6. IRRIGATION RECORDS TABLE
CREATE TABLE IF NOT EXISTS irrigation_records (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    soil_moisture DOUBLE PRECISION,
    rainfall_expected VARCHAR(10),
    crop_stage VARCHAR(50),
    recommendation TEXT,
    created_at TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 7. ALERTS TABLE
CREATE TABLE IF NOT EXISTS alerts (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    category VARCHAR(30) NOT NULL,
    severity VARCHAR(10) DEFAULT 'medium',
    message TEXT NOT NULL,
    is_read BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- -----------------------------------------------------------------------------
-- PERFORMANCE INDEXES
-- -----------------------------------------------------------------------------
CREATE INDEX IF NOT EXISTS idx_crop_records_user_id ON crop_records(user_id);
CREATE INDEX IF NOT EXISTS idx_disease_predictions_user_id ON disease_predictions(user_id);
CREATE INDEX IF NOT EXISTS idx_soil_records_user_id ON soil_records(user_id);
CREATE INDEX IF NOT EXISTS idx_weather_records_user_id ON weather_records(user_id);
CREATE INDEX IF NOT EXISTS idx_irrigation_records_user_id ON irrigation_records(user_id);
CREATE INDEX IF NOT EXISTS idx_alerts_user_id_read ON alerts(user_id, is_read);

-- -----------------------------------------------------------------------------
-- SAMPLE DEMO DATA (Optional - can also be created automatically on app startup)
-- Password for 'demo' user is 'demo1234'
-- -----------------------------------------------------------------------------
INSERT INTO users (id, full_name, username, email, password_hash, farm_location, preferred_language)
VALUES (
    1,
    'Ramesh Farmer',
    'demo',
    'demo@smartagri.local',
    'scrypt:32768:8:1$xHkG3n...$demo_hash_or_use_app_seed',
    'Tekkali, Andhra Pradesh',
    'en'
)
ON CONFLICT (username) DO NOTHING;

-- Reset identity sequence if demo user was inserted
SELECT setval(pg_get_serial_sequence('users', 'id'), COALESCE(MAX(id), 1)) FROM users;
