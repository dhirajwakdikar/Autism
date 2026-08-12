import sqlite3
import os
from datetime import datetime

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)


# ============================================================
# DATABASE PATH
# ============================================================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

DB_FOLDER = os.path.join(
    BASE_DIR,
    "database"
)

os.makedirs(
    DB_FOLDER,
    exist_ok=True
)

DB_PATH = os.path.join(
    DB_FOLDER,
    "autism.db"
)


# ============================================================
# DATABASE CONNECTION
# ============================================================

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


# ============================================================
# CURRENT DATETIME
# ============================================================

def current_datetime():

    return datetime.now().strftime(
        "%d-%m-%Y %H:%M:%S"
    )


# ============================================================
# SAFE FLOAT
# ============================================================

def safe_float(value, default=0.0):

    """
    Converts confidence values safely to float.

    Prevents:
        TypeError: must be real number, not str
    """

    if value is None:
        return default

    try:

        if isinstance(value, str):

            value = value.strip()

            if not value:
                return default

            # Remove percentage sign if present
            value = value.replace("%", "")

        return float(value)

    except (
        ValueError,
        TypeError
    ):

        return default


# ============================================================
# NORMALIZE ROW
# ============================================================

def normalize_prediction_row(row):

    """
    Converts SQLite Row to a dictionary and guarantees
    confidence is a float.
    """

    if row is None:
        return None

    data = dict(row)

    data["confidence"] = safe_float(
        data.get("confidence", 0)
    )

    return data


# ============================================================
# CREATE DATABASE
# ============================================================

def create_database():

    conn = get_connection()

    cursor = conn.cursor()

    # ========================================================
    # USERS
    # ========================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            full_name TEXT NOT NULL,

            username TEXT UNIQUE NOT NULL,

            email TEXT UNIQUE NOT NULL,

            phone TEXT,

            gender TEXT,

            dob TEXT,

            city TEXT,

            password TEXT NOT NULL,

            created_at TEXT NOT NULL

        )
    """)


    # ========================================================
    # PATIENT INFORMATION PREDICTIONS
    # ========================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            user_id INTEGER NOT NULL,

            patient_name TEXT,

            age INTEGER,

            gender TEXT,

            prediction TEXT,

            confidence REAL,

            created_at TEXT NOT NULL,

            FOREIGN KEY (user_id)
                REFERENCES users(id)
                ON DELETE CASCADE

        )
    """)


    # ========================================================
    # FACE SCANS
    # ========================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS face_scans (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            user_id INTEGER NOT NULL,

            patient_name TEXT,

            image_path TEXT,

            prediction TEXT,

            confidence REAL,

            created_at TEXT NOT NULL,

            FOREIGN KEY (user_id)
                REFERENCES users(id)
                ON DELETE CASCADE

        )
    """)


    conn.commit()

    conn.close()


# ============================================================
# REGISTER USER
# ============================================================

def register_user(
    full_name,
    username,
    email,
    phone,
    gender,
    dob,
    city,
    password
):

    conn = get_connection()

    cursor = conn.cursor()

    full_name = (full_name or "").strip()
    username = (username or "").strip()
    email = (email or "").strip().lower()
    phone = (phone or "").strip()
    gender = (gender or "").strip()
    dob = (dob or "").strip()
    city = (city or "").strip()


    if not full_name:

        conn.close()

        return False, "Full name is required."


    if not username:

        conn.close()

        return False, "Username is required."


    if not email:

        conn.close()

        return False, "Email address is required."


    if not password:

        conn.close()

        return False, "Password is required."


    if len(password) < 8:

        conn.close()

        return (
            False,
            "Password must contain at least 8 characters."
        )


    # --------------------------------------------------------
    # EMAIL CHECK
    # --------------------------------------------------------

    cursor.execute("""
        SELECT id
        FROM users
        WHERE LOWER(email) = ?
        LIMIT 1
    """, (email,))

    existing_email = cursor.fetchone()


    if existing_email:

        conn.close()

        return False, "Email already registered."


    # --------------------------------------------------------
    # USERNAME CHECK
    # --------------------------------------------------------

    cursor.execute("""
        SELECT id
        FROM users
        WHERE LOWER(username) = ?
        LIMIT 1
    """, (username.lower(),))

    existing_username = cursor.fetchone()


    if existing_username:

        conn.close()

        return False, "Username already exists."


    # --------------------------------------------------------
    # PASSWORD HASH
    # --------------------------------------------------------

    hashed_password = generate_password_hash(
        password
    )


    # --------------------------------------------------------
    # INSERT USER
    # --------------------------------------------------------

    try:

        cursor.execute("""
            INSERT INTO users (

                full_name,
                username,
                email,
                phone,
                gender,
                dob,
                city,
                password,
                created_at

            )

            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)

        """, (

            full_name,
            username,
            email,
            phone,
            gender,
            dob,
            city,
            hashed_password,
            current_datetime()

        ))

        conn.commit()

    except sqlite3.IntegrityError:

        conn.rollback()

        conn.close()

        return (
            False,
            "Email or username is already registered."
        )


    conn.close()

    return True, "Registration successful."


# ============================================================
# LOGIN USER
# ============================================================

def login_user(email, password):

    conn = get_connection()

    cursor = conn.cursor()

    email = (email or "").strip().lower()


    cursor.execute("""
        SELECT *
        FROM users
        WHERE LOWER(email) = ?
        LIMIT 1
    """, (email,))


    user = cursor.fetchone()

    conn.close()


    if user is None:

        return None


    try:

        password_correct = check_password_hash(
            user["password"],
            password
        )

    except (
        ValueError,
        TypeError
    ):

        password_correct = False


    if password_correct:

        return user


    return None


# ============================================================
# GET USER
# ============================================================

def get_user(user_id):

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute("""
        SELECT *
        FROM users
        WHERE id = ?
    """, (user_id,))


    user = cursor.fetchone()

    conn.close()

    return user


# ============================================================
# GET USER BY EMAIL
# ============================================================

def get_user_by_email(email):

    conn = get_connection()

    cursor = conn.cursor()

    email = (email or "").strip().lower()


    cursor.execute("""
        SELECT *
        FROM users
        WHERE LOWER(email) = ?
        LIMIT 1
    """, (email,))


    user = cursor.fetchone()

    conn.close()

    return user


# ============================================================
# GET USER BY USERNAME
# ============================================================

def get_user_by_username(username):

    conn = get_connection()

    cursor = conn.cursor()

    username = (username or "").strip().lower()


    cursor.execute("""
        SELECT *
        FROM users
        WHERE LOWER(username) = ?
        LIMIT 1
    """, (username,))


    user = cursor.fetchone()

    conn.close()

    return user


# ============================================================
# RESET PASSWORD
# ============================================================

def reset_password(
    email,
    new_password
):

    conn = get_connection()

    cursor = conn.cursor()

    email = (email or "").strip().lower()


    cursor.execute("""
        SELECT id
        FROM users
        WHERE LOWER(email) = ?
        LIMIT 1
    """, (email,))


    user = cursor.fetchone()


    if user is None:

        conn.close()

        return (
            False,
            "No account was found with this email address."
        )


    if (
        not new_password
        or len(new_password) < 8
    ):

        conn.close()

        return (
            False,
            "Password must contain at least 8 characters."
        )


    hashed_password = generate_password_hash(
        new_password
    )


    cursor.execute("""
        UPDATE users
        SET password = ?
        WHERE id = ?
    """, (
        hashed_password,
        user["id"]
    ))


    conn.commit()

    conn.close()


    return (
        True,
        "Password reset successfully."
    )


# ============================================================
# UPDATE USER PROFILE
# ============================================================

def update_user(
    user_id,
    full_name,
    phone,
    city
):

    conn = get_connection()

    cursor = conn.cursor()


    full_name = (full_name or "").strip()
    phone = (phone or "").strip()
    city = (city or "").strip()


    cursor.execute("""
        UPDATE users

        SET
            full_name = ?,
            phone = ?,
            city = ?

        WHERE id = ?

    """, (

        full_name,
        phone,
        city,
        user_id

    ))


    conn.commit()

    conn.close()


# ============================================================
# SAVE PATIENT INFORMATION PREDICTION
# ============================================================

def save_prediction(
    user_id,
    patient_data,
    prediction,
    confidence
):

    conn = get_connection()

    cursor = conn.cursor()


    # --------------------------------------------------------
    # Prediction text
    # --------------------------------------------------------

    if prediction == 1:

        prediction_text = "Autistic"

    elif prediction == 0:

        prediction_text = "Not Autistic"

    else:

        prediction_text = str(
            prediction
        )


    # --------------------------------------------------------
    # Confidence
    # --------------------------------------------------------

    confidence = safe_float(
        confidence
    )


    # --------------------------------------------------------
    # Age
    # --------------------------------------------------------

    try:

        age = int(
            patient_data.get(
                "age",
                0
            )
        )

    except (
        ValueError,
        TypeError
    ):

        age = 0


    # --------------------------------------------------------
    # INSERT
    # --------------------------------------------------------

    cursor.execute("""
        INSERT INTO predictions (

            user_id,
            patient_name,
            age,
            gender,
            prediction,
            confidence,
            created_at

        )

        VALUES (?, ?, ?, ?, ?, ?, ?)

    """, (

        user_id,

        patient_data.get(
            "patient_name",
            ""
        ),

        age,

        patient_data.get(
            "gender",
            ""
        ),

        prediction_text,

        confidence,

        current_datetime()

    ))


    conn.commit()

    prediction_id = cursor.lastrowid

    conn.close()

    return prediction_id


# ============================================================
# GET USER PATIENT PREDICTIONS
# ============================================================

def get_predictions(user_id):

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute("""
        SELECT *

        FROM predictions

        WHERE user_id = ?

        ORDER BY id DESC

    """, (user_id,))


    rows = cursor.fetchall()

    conn.close()


    return [
        normalize_prediction_row(row)
        for row in rows
    ]


# ============================================================
# GET PATIENT PREDICTION COUNT
# ============================================================

def get_prediction_count(user_id):

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute("""
        SELECT COUNT(*)

        FROM predictions

        WHERE user_id = ?

    """, (user_id,))


    count = cursor.fetchone()[0]

    conn.close()

    return count


# ============================================================
# GET SINGLE PATIENT PREDICTION
# ============================================================

def get_prediction_by_id(
    patient_id,
    user_id=None
):

    conn = get_connection()

    cursor = conn.cursor()


    if user_id is not None:

        cursor.execute("""
            SELECT *

            FROM predictions

            WHERE id = ?

            AND user_id = ?

        """, (
            patient_id,
            user_id
        ))

    else:

        cursor.execute("""
            SELECT *

            FROM predictions

            WHERE id = ?

        """, (
            patient_id,
        ))


    patient = cursor.fetchone()

    conn.close()


    return normalize_prediction_row(
        patient
    )


# ============================================================
# DELETE PATIENT PREDICTION
# ============================================================

def delete_prediction(
    patient_id,
    user_id=None
):

    conn = get_connection()

    cursor = conn.cursor()


    if user_id is not None:

        cursor.execute("""
            DELETE FROM predictions

            WHERE id = ?

            AND user_id = ?

        """, (
            patient_id,
            user_id
        ))

    else:

        cursor.execute("""
            DELETE FROM predictions

            WHERE id = ?

        """, (
            patient_id,
        ))


    conn.commit()

    deleted = cursor.rowcount > 0

    conn.close()

    return deleted


# ============================================================
# SAVE FACE SCAN
# ============================================================

def save_face_scan(
    user_id,
    patient_name="",
    image_path="",
    prediction="",
    confidence=0
):

    conn = get_connection()

    cursor = conn.cursor()


    confidence = safe_float(
        confidence
    )


    cursor.execute("""
        INSERT INTO face_scans (

            user_id,
            patient_name,
            image_path,
            prediction,
            confidence,
            created_at

        )

        VALUES (?, ?, ?, ?, ?, ?)

    """, (

        user_id,

        patient_name or "",

        image_path or "",

        prediction or "",

        confidence,

        current_datetime()

    ))


    conn.commit()

    scan_id = cursor.lastrowid

    conn.close()

    return scan_id


# ============================================================
# GET USER FACE SCANS
# ============================================================

def get_face_scans(user_id):

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute("""
        SELECT *

        FROM face_scans

        WHERE user_id = ?

        ORDER BY id DESC

    """, (user_id,))


    rows = cursor.fetchall()

    conn.close()


    return [
        normalize_prediction_row(row)
        for row in rows
    ]


# ============================================================
# GET FACE SCAN COUNT
# ============================================================

def get_face_scan_count(user_id):

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute("""
        SELECT COUNT(*)

        FROM face_scans

        WHERE user_id = ?

    """, (user_id,))


    count = cursor.fetchone()[0]

    conn.close()

    return count


# ============================================================
# GET SINGLE FACE SCAN
# ============================================================

def get_face_scan_by_id(
    scan_id,
    user_id=None
):

    conn = get_connection()

    cursor = conn.cursor()


    if user_id is not None:

        cursor.execute("""
            SELECT *

            FROM face_scans

            WHERE id = ?

            AND user_id = ?

        """, (
            scan_id,
            user_id
        ))

    else:

        cursor.execute("""
            SELECT *

            FROM face_scans

            WHERE id = ?

        """, (
            scan_id,
        ))


    scan = cursor.fetchone()

    conn.close()


    return normalize_prediction_row(
        scan
    )


# ============================================================
# DELETE FACE SCAN
# ============================================================

def delete_face_scan(
    scan_id,
    user_id=None
):

    conn = get_connection()

    cursor = conn.cursor()


    if user_id is not None:

        cursor.execute("""
            DELETE FROM face_scans

            WHERE id = ?

            AND user_id = ?

        """, (
            scan_id,
            user_id
        ))

    else:

        cursor.execute("""
            DELETE FROM face_scans

            WHERE id = ?

        """, (
            scan_id,
        ))


    conn.commit()

    deleted = cursor.rowcount > 0

    conn.close()

    return deleted


# ============================================================
# GET ALL PATIENT PREDICTIONS
# ============================================================

def get_all_predictions():

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute("""
        SELECT *

        FROM predictions

        ORDER BY id DESC

    """)


    rows = cursor.fetchall()

    conn.close()


    return [
        normalize_prediction_row(row)
        for row in rows
    ]


# ============================================================
# GET ALL FACE SCANS
# ============================================================

def get_all_face_scans():

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute("""
        SELECT *

        FROM face_scans

        ORDER BY id DESC

    """)


    rows = cursor.fetchall()

    conn.close()


    return [
        normalize_prediction_row(row)
        for row in rows
    ]


# ============================================================
# USER STATISTICS
# ============================================================

def get_user_statistics(user_id):

    conn = get_connection()

    cursor = conn.cursor()


    # --------------------------------------------------------
    # FACE SCANS
    # --------------------------------------------------------

    cursor.execute("""
        SELECT COUNT(*)

        FROM face_scans

        WHERE user_id = ?

    """, (
        user_id,
    ))


    face_scans = cursor.fetchone()[0]


    # --------------------------------------------------------
    # PATIENT PREDICTIONS
    # --------------------------------------------------------

    cursor.execute("""
        SELECT COUNT(*)

        FROM predictions

        WHERE user_id = ?

    """, (
        user_id,
    ))


    patient_predictions = (
        cursor.fetchone()[0]
    )


    # --------------------------------------------------------
    # REPORTS
    #
    # Reports belong to patient screening.
    # Face scans are NOT included.
    # --------------------------------------------------------

    total_reports = patient_predictions


    # --------------------------------------------------------
    # AUTISTIC
    # --------------------------------------------------------

    cursor.execute("""
        SELECT COUNT(*)

        FROM predictions

        WHERE user_id = ?

        AND prediction = 'Autistic'

    """, (
        user_id,
    ))


    autistic_predictions = (
        cursor.fetchone()[0]
    )


    # --------------------------------------------------------
    # NOT AUTISTIC
    # --------------------------------------------------------

    cursor.execute("""
        SELECT COUNT(*)

        FROM predictions

        WHERE user_id = ?

        AND prediction = 'Not Autistic'

    """, (
        user_id,
    ))


    not_autistic_predictions = (
        cursor.fetchone()[0]
    )


    # --------------------------------------------------------
    # RESULT
    # --------------------------------------------------------

    statistics = {

        "face_scans":
            face_scans,

        "patient_predictions":
            patient_predictions,

        "total_predictions":
            patient_predictions,

        "total_reports":
            total_reports,

        "autistic_predictions":
            autistic_predictions,

        "not_autistic_predictions":
            not_autistic_predictions

    }


    conn.close()

    return statistics


# ============================================================
# INITIALIZE DATABASE
# ============================================================

create_database()