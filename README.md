# 🌾 Smart Agriculture: Crop Disease and Farm Advisory System

A full-stack Flask web app that helps farmers identify possible crop leaf
diseases and get simple advisory recommendations based on crop images,
soil conditions, weather data, and historical farm records.

## Tech Stack

- **Frontend:** HTML5, CSS3, JavaScript, Chart.js
- **Backend:** Python Flask
- **Database:** Supabase (PostgreSQL) via Flask-SQLAlchemy
- **Image Processing:** OpenCV
- **ML:** Color-heuristic classifier & extensible predictor

## Setup

```bash
# 1. Create and activate a virtual environment (recommended)
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure Supabase
# Copy .env.example to .env and add your Supabase connection string:
# DATABASE_URL=postgresql://postgres:[PASSWORD]@db.[YOUR-REF].supabase.co:5432/postgres?sslmode=require

# 4. Run the app
python app.py
```

Open **http://127.0.0.1:5000** in your browser.

`DATABASE_URL` is required. The app does not fall back to local SQLite.

### Supabase Setup & Migration

1. **Get Connection String**:
   In your Supabase project, go to **Project Settings > Database > Connection string (URI)**.
2. **Add to `.env`**:
   Paste the URI into `.env` as `DATABASE_URL`.
3. **Migrate existing SQLite data**:
   ```bash
   python migrate_to_supabase.py
   ```
4. **Or run SQL Schema manually**:
   You can also execute the DDL script in [`database/supabase_schema.sql`](database/supabase_schema.sql) in the Supabase SQL Editor.

### Demo account
- Username: `demo`
- Password: `demo1234`

## Project Structure

```
smart_agri/
├── app.py                  # Main Flask application + app factory
├── config.py                # App configuration
├── extensions.py            # Shared SQLAlchemy `db` instance
├── models.py                 # Database models (users, crop_records, ...)
├── translations.py          # English / Telugu strings
├── routes/                   # Blueprints (auth, dashboard, disease, soil, ...)
├── services/                 # Recommendation & business logic
├── ml_model/                 # OpenCV preprocessing + prediction (predictor.py)
├── templates/                 # Jinja2 HTML templates
├── static/css/style.css      # Agriculture-themed styling
├── static/js/                 # main.js (UI), charts.js (Chart.js)
├── static/uploads/            # Uploaded leaf images
└── database/                  # Supabase schema and legacy SQLite source data
```

## Adding a Real Trained Model

Replace the placeholder logic in `ml_model/predictor.py::predict_disease()`
with a call to a trained Keras model — output classes should match
`ml_model/labels.py::CLASS_NAMES`. Instructions are documented inline in
that file.

## Notes

- All farm/weather/irrigation/soil recommendations are **advisory only**
  and are clearly labeled as such in the UI.
- Each farmer can only see their own records (session-based auth,
  password hashing via Werkzeug).
- To add a new crop/disease class, edit `ml_model/labels.py`.
- To integrate a live weather API later, replace the manual input in
  `routes/weather.py` while keeping `services/weather_service.py`'s
  function signature the same.
