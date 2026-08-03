import sqlite3
from datetime import datetime
import os

# ==========================
# Database Path
# ==========================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database", "autism.db")


# ==========================
# Create Database
# ==========================

def create_database():

    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS predictions (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        patient_name TEXT,

        age INTEGER,

        gender TEXT,

        prediction TEXT,

        confidence REAL,

        created_at TEXT

    )
    """)

    conn.commit()
    conn.close()


# ==========================
# Save Prediction
# ==========================

def save_prediction(patient_data, prediction, confidence):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    patient_name = patient_data.get("patient_name", "Unknown")
    age = patient_data.get("age", 0)
    gender = patient_data.get("gender", "")

    prediction_text = "Autistic" if prediction == 1 else "Not Autistic"

    confidence_value = float(confidence) if confidence is not None else None

    cursor.execute("""
        INSERT INTO predictions
        (
            patient_name,
            age,
            gender,
            prediction,
            confidence,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        patient_name,
        age,
        gender,
        prediction_text,
        confidence_value,
        datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    ))

    conn.commit()
    conn.close()


# ==========================
# Get All Predictions
# ==========================

def get_predictions():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM predictions
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows


# ==========================
# Initialize Database
# ==========================

create_database()