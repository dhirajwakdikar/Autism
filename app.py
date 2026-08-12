import os
import sqlite3
import datetime
from functools import wraps

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash
)

from werkzeug.security import generate_password_hash, check_password_hash


# ============================================================
# APP CONFIGURATION
# ============================================================

app = Flask(__name__)

app.secret_key = os.environ.get(
    "SECRET_KEY",
    "autism-vision-ai-secret-key-change-this"
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "autism.db")


# ============================================================
# DATABASE
# ============================================================

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()

    # Users table
    conn.execute("""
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
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Screenings table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS screenings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,

            username TEXT,

            patient_name TEXT,
            age INTEGER,
            gender TEXT,
            country TEXT,
            ethnicity TEXT,
            relationship TEXT,
            screening_date TEXT,

            q1 TEXT,
            q2 TEXT,
            q3 TEXT,
            q4 TEXT,
            q5 TEXT,
            q6 TEXT,
            q7 TEXT,
            q8 TEXT,
            q9 TEXT,
            q10 TEXT,

            A1_Score INTEGER DEFAULT 0,
            A2_Score INTEGER DEFAULT 0,
            A3_Score INTEGER DEFAULT 0,
            A4_Score INTEGER DEFAULT 0,
            A5_Score INTEGER DEFAULT 0,
            A6_Score INTEGER DEFAULT 0,
            A7_Score INTEGER DEFAULT 0,
            A8_Score INTEGER DEFAULT 0,
            A9_Score INTEGER DEFAULT 0,
            A10_Score INTEGER DEFAULT 0,

            result INTEGER DEFAULT 0,
            prediction TEXT,
            confidence REAL,

            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()

    # Ensure older schemas still support profile fields.
    existing_user_columns = [
        row[1]
        for row in conn.execute("PRAGMA table_info(users)").fetchall()
    ]

    for column_name, column_type in [
        ("full_name", "TEXT"),
        ("phone", "TEXT"),
        ("gender", "TEXT"),
        ("dob", "TEXT"),
        ("city", "TEXT")
    ]:
        if column_name not in existing_user_columns:
            conn.execute(
                f"ALTER TABLE users ADD COLUMN {column_name} {column_type}"
            )

    conn.commit()
    conn.close()


# ============================================================
# LOGIN REQUIRED
# ============================================================

def login_required(view_function):
    @wraps(view_function)
    def wrapped_view(*args, **kwargs):

        if "user_id" not in session:
            return redirect(url_for("login"))

        return view_function(*args, **kwargs)

    return wrapped_view


# ============================================================
# SCORE CALCULATION
# ============================================================

def calculate_scores(form):

    scores = {}

    for i in range(1, 11):

        answer = form.get(
            f"q{i}",
            ""
        ).strip().lower()

        scores[f"A{i}_Score"] = 1 if answer == "yes" else 0

    return scores


def calculate_result(scores):

    total_score = sum(scores.values())

    # Application screening rule.
    # This is NOT a medical diagnosis.
    if total_score >= 6:
        prediction = "Autistic"
    else:
        prediction = "Not Autistic"

    confidence = (total_score / 10) * 100

    return total_score, prediction, confidence


# ============================================================
# ROW TO DICTIONARY
# ============================================================

def row_to_dict(row):

    if row is None:
        return {}

    return dict(row)


def get_user_screenings():

    conn = get_db()

    screenings = conn.execute(
        """
        SELECT *
        FROM screenings
        WHERE username = ?
        ORDER BY id DESC
        """,
        (session["username"],)
    ).fetchall()

    conn.close()

    return [row_to_dict(row) for row in screenings]


# ============================================================
# HOME
# ============================================================

@app.route("/")
def home():

    return render_template("home.html")


# ============================================================
# LOGIN
# ============================================================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        # IMPORTANT:
        # login.html uses name="email"
        email = request.form.get(
            "email",
            ""
        ).strip()

        password = request.form.get(
            "password",
            ""
        )

        if not email or not password:

            flash(
                "Please enter email and password.",
                "error"
            )

            return render_template("login.html")

        conn = get_db()

        # Login using EMAIL because login.html
        # sends the field named "email".
        user = conn.execute(
            """
            SELECT *
            FROM users
            WHERE LOWER(email) = LOWER(?)
            """,
            (email,)
        ).fetchone()

        conn.close()

        if user is None:

            flash(
                "Invalid email or password.",
                "error"
            )

            return render_template("login.html")

        stored_password = user["password"]

        try:
            password_valid = check_password_hash(
                stored_password,
                password
            )
        except Exception:
            password_valid = (
                stored_password == password
            )

        if not password_valid:

            flash(
                "Invalid email or password.",
                "error"
            )

            return render_template("login.html")

        # ----------------------------------------------------
        # LOGIN SUCCESS
        # ----------------------------------------------------

        session.clear()

        session["user_id"] = user["id"]
        session["username"] = user["username"]
        session["email"] = user["email"]
        session["full_name"] = (
            user["full_name"]
            if user["full_name"]
            else user["username"]
        )

        session.permanent = bool(
            request.form.get("remember")
        )

        # DIRECTLY OPEN DASHBOARD
        return redirect(
            url_for("dashboard")
        )

    return render_template("login.html")


# ============================================================
# REGISTER
# ============================================================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form.get(
            "username",
            ""
        ).strip()

        email = request.form.get(
            "email",
            ""
        ).strip()

        password = request.form.get(
            "password",
            ""
        )

        confirm_password = request.form.get(
            "confirm_password",
            ""
        )

        # Some registration templates use
        # "confirmPassword", so support that too.
        if not confirm_password:

            confirm_password = request.form.get(
                "confirmPassword",
                ""
            )

        if not username:

            flash(
                "Username is required.",
                "error"
            )

            return render_template(
                "register.html"
            )

        if not email:

            flash(
                "Email is required.",
                "error"
            )

            return render_template(
                "register.html"
            )

        full_name = request.form.get(
            "full_name",
            ""
        ).strip()

        phone = request.form.get(
            "phone",
            ""
        ).strip()

        gender = request.form.get(
            "gender",
            ""
        ).strip()

        dob = request.form.get(
            "dob",
            ""
        ).strip()

        city = request.form.get(
            "city",
            ""
        ).strip()

        if not full_name:

            flash(
                "Full name is required.",
                "error"
            )

            return render_template(
                "register.html"
            )

        if not password:

            flash(
                "Password is required.",
                "error"
            )

            return render_template(
                "register.html"
            )

        if confirm_password and password != confirm_password:

            flash(
                "Passwords do not match.",
                "error"
            )

            return render_template(
                "register.html"
            )

        conn = get_db()

        # Check username
        existing_username = conn.execute(
            """
            SELECT id
            FROM users
            WHERE LOWER(username) = LOWER(?)
            """,
            (username,)
        ).fetchone()

        if existing_username:

            conn.close()

            flash(
                "Username already exists.",
                "error"
            )

            return render_template(
                "register.html"
            )

        # Check email
        existing_email = conn.execute(
            """
            SELECT id
            FROM users
            WHERE LOWER(email) = LOWER(?)
            """,
            (email,)
        ).fetchone()

        if existing_email:

            conn.close()

            flash(
                "Email already exists.",
                "error"
            )

            return render_template(
                "register.html"
            )

        hashed_password = generate_password_hash(
            password
        )

        conn.execute(
            """
            INSERT INTO users
            (
                full_name,
                username,
                email,
                phone,
                gender,
                dob,
                city,
                password
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                full_name,
                username,
                email,
                phone,
                gender,
                dob,
                city,
                hashed_password
            )
        )

        conn.commit()
        conn.close()

        flash(
            "Registration successful. Please login.",
            "success"
        )

        return redirect(
            url_for("login")
        )

    return render_template(
        "register.html"
    )
# ============================================================
# FORGOT PASSWORD
# ============================================================

@app.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()

        if not email:
            flash(
                "Please enter your email address.",
                "error"
            )

            return render_template("forgot_password.html")

        conn = get_db()

        user = conn.execute(
            """
            SELECT id, full_name, username, email
            FROM users
            WHERE LOWER(email) = LOWER(?)
            """,
            (email,)
        ).fetchone()

        conn.close()

        if user is None:
            flash(
                "No account was found with that email address.",
                "error"
            )

            return render_template(
                "forgot_password.html",
                email=email
            )

        # Store the email temporarily for the reset page.
        session["reset_email"] = user["email"]

        return redirect(
            url_for("reset_password")
        )

    return render_template("forgot_password.html")


# ============================================================
# RESET PASSWORD
# ============================================================

@app.route("/reset-password", methods=["GET", "POST"])
def reset_password():

    email = session.get("reset_email")

    if not email:
        flash(
            "Please request a password reset first.",
            "error"
        )

        return redirect(
            url_for("forgot_password")
        )

    if request.method == "POST":

        password = request.form.get(
            "password",
            ""
        )

        confirm_password = request.form.get(
            "confirm_password",
            ""
        )

        # Also support templates using confirmPassword
        if not confirm_password:
            confirm_password = request.form.get(
                "confirmPassword",
                ""
            )

        if not password:
            flash(
                "Please enter a new password.",
                "error"
            )

            return render_template(
                "reset_password.html"
            )

        if len(password) < 6:
            flash(
                "Password must be at least 6 characters.",
                "error"
            )

            return render_template(
                "reset_password.html"
            )

        if password != confirm_password:
            flash(
                "Passwords do not match.",
                "error"
            )

            return render_template(
                "reset_password.html"
            )

        hashed_password = generate_password_hash(
            password
        )

        conn = get_db()

        cursor = conn.execute(
            """
            UPDATE users
            SET password = ?
            WHERE LOWER(email) = LOWER(?)
            """,
            (
                hashed_password,
                email
            )
        )

        conn.commit()

        updated = cursor.rowcount

        conn.close()

        if updated == 0:
            session.pop("reset_email", None)

            flash(
                "Unable to reset the password.",
                "error"
            )

            return redirect(
                url_for("forgot_password")
            )

        # Remove reset information after successful reset.
        session.pop("reset_email", None)

        flash(
            "Password reset successfully. Please login.",
            "success"
        )

        return redirect(
            url_for("login")
        )

    return render_template(
        "reset_password.html"
    )

# ============================================================
# LOGOUT
# ============================================================

@app.route("/logout")
def logout():

    session.clear()

    return redirect(
        url_for("home")
    )


# ============================================================
# DASHBOARD
# ============================================================

@app.route("/dashboard")
@login_required
def dashboard():

    conn = get_db()

    screenings = conn.execute(
        """
        SELECT *
        FROM screenings
        WHERE username = ?
        ORDER BY id DESC
        """,
        (session["username"],)
    ).fetchall()

    conn.close()

    screenings = [
        row_to_dict(row)
        for row in screenings
    ]

    return render_template(
        "dashboard.html",
        screenings=screenings
    )


# ============================================================
# PATIENT INFO
# ============================================================

@app.route(
    "/patient-info",
    methods=["GET", "POST"]
)
@login_required
def patient_info():

    if request.method == "POST":

        session["patient_info"] = {

            "patient_name": request.form.get(
                "patient_name",
                ""
            ),

            "age": request.form.get(
                "age",
                ""
            ),

            "gender": request.form.get(
                "gender",
                ""
            ),

            "country": request.form.get(
                "country",
                ""
            ),

            "ethnicity": request.form.get(
                "ethnicity",
                ""
            ),

            "relationship": request.form.get(
                "relationship",
                ""
            ),

            "screening_date": request.form.get(
                "screening_date",
                ""
            )
        }

        return redirect(
            url_for("screening")
        )

    # For GET requests redirect to the canonical /screening page
    return redirect(url_for('screening'))


# ============================================================
# QUESTIONNAIRE PREDICT
# ============================================================

@app.route(
    "/questionnaire-predict",
    methods=["POST"]
)
@login_required
def questionnaire_predict():

    patient_name = request.form.get(
        "patient_name",
        ""
    ).strip()

    age_text = request.form.get(
        "age",
        ""
    ).strip()

    gender = request.form.get(
        "gender",
        ""
    ).strip()

    country_of_res = request.form.get(
        "country_of_res",
        ""
    ).strip()

    ethnicity = request.form.get(
        "ethnicity",
        ""
    ).strip()

    relationship = request.form.get(
        "relation",
        ""
    ).strip()

    # Accept either 'relation' or 'relationship' from different templates
    if not relationship:
        relationship = request.form.get(
            "relationship",
            ""
        ).strip()

    # Normalize casing (e.g. 'self' -> 'Self')
    if relationship:
        relationship = relationship.title()

    # Enforce allowed relation values; fallback to 'Other'
    allowed_relations = {
        'Self', 'Parent', 'Guardian', 'Sibling',
        'Relative', 'Doctor', 'Teacher', 'Other'
    }

    if relationship and relationship not in allowed_relations:
        relationship = 'Other'

    jaundice = request.form.get(
        "jaundice",
        ""
    ).strip().lower()

    autism = request.form.get(
        "autism",
        ""
    ).strip().lower()

    used_app_before = request.form.get(
        "used_app_before",
        ""
    ).strip().lower()

    screening_date = request.form.get(
        "screening_date",
        ""
    ).strip()

    if not screening_date:
        screening_date = datetime.date.today().isoformat()

    required_fields = {
        "Age": age_text,
        "Gender": gender,
        "Country": country_of_res,
        "Ethnicity": ethnicity,
        "Relationship": relationship,
        "Born with jaundice": jaundice,
        "Autism present": autism,
        "Used app before": used_app_before
    }

    for field_name, value in required_fields.items():

        if not value:

            flash(
                f"{field_name} is required.",
                "error"
            )

            return render_template(
                "patient_info.html"
            )

    try:

        age = int(age_text)

    except ValueError:

        flash(
            "Age must be a valid number.",
            "error"
        )

        return render_template(
            "patient_info.html"
        )

    answers = {}
    scores = {}

    for i in range(1, 11):

        answer_value = request.form.get(
            f"A{i}_Score",
            ""
        ).strip()

        if answer_value not in ("0", "1"):
            answer_text = request.form.get(
                f"q{i}",
                ""
            ).strip().lower()

            if answer_text not in ("yes", "no"):

                flash(
                    f"Please answer question {i}.",
                    "error"
                )

                return render_template(
                    "patient_info.html"
                )

            answer_value = "1" if answer_text == "yes" else "0"

        answers[f"q{i}"] = (
            "yes" if answer_value == "1" else "no"
        )

        scores[f"A{i}_Score"] = int(answer_value)

    total_score, prediction, confidence = (
        calculate_result(scores)
    )

    conn = get_db()

    cursor = conn.execute(
        """
        INSERT INTO screenings
        (
            username,
            patient_name,
            age,
            gender,
            country,
            ethnicity,
            relationship,
            screening_date,
            q1,
            q2,
            q3,
            q4,
            q5,
            q6,
            q7,
            q8,
            q9,
            q10,
            A1_Score,
            A2_Score,
            A3_Score,
            A4_Score,
            A5_Score,
            A6_Score,
            A7_Score,
            A8_Score,
            A9_Score,
            A10_Score,
            result,
            prediction,
            confidence
        )
        VALUES
        (
            ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
        )
        """,
        (
            session["username"],
            patient_name,
            age,
            gender,
            country_of_res,
            ethnicity,
            relationship,
            screening_date,
            answers["q1"],
            answers["q2"],
            answers["q3"],
            answers["q4"],
            answers["q5"],
            answers["q6"],
            answers["q7"],
            answers["q8"],
            answers["q9"],
            answers["q10"],
            scores["A1_Score"],
            scores["A2_Score"],
            scores["A3_Score"],
            scores["A4_Score"],
            scores["A5_Score"],
            scores["A6_Score"],
            scores["A7_Score"],
            scores["A8_Score"],
            scores["A9_Score"],
            scores["A10_Score"],
            total_score,
            prediction,
            confidence
        )
    )

    screening_id = cursor.lastrowid

    conn.commit()
    conn.close()

    session["last_screening_id"] = screening_id

    return redirect(
        url_for(
            "result",
            screening_id=screening_id
        )
    )


# ============================================================
# SCREENING
# ============================================================

@app.route(
    "/screening",
    methods=["GET", "POST"]
)
@login_required
def screening():

    # ========================================================
    # POST = SUBMIT SCREENING
    # ========================================================

    if request.method == "POST":

        # ----------------------------------------------------
        # PATIENT INFORMATION
        # ----------------------------------------------------

        patient_name = request.form.get(
            "patient_name",
            ""
        ).strip()

        age_text = request.form.get(
            "age",
            ""
        ).strip()

        gender = request.form.get(
            "gender",
            ""
        ).strip()

        country = request.form.get(
            "country",
            ""
        ).strip()

        ethnicity = request.form.get(
            "ethnicity",
            ""
        ).strip()

        relationship = request.form.get(
            "relationship",
            ""
        ).strip()

        # Accept either 'relationship' or legacy 'relation'
        if not relationship:
            relationship = request.form.get(
                "relation",
                ""
            ).strip()

        if relationship:
            relationship = relationship.title()

        # Enforce allowed relation values; fallback to 'Other'
        allowed_relations = {
            'Self', 'Parent', 'Guardian', 'Sibling',
            'Relative', 'Doctor', 'Teacher', 'Other'
        }

        if relationship and relationship not in allowed_relations:
            relationship = 'Other'

        screening_date = request.form.get(
            "screening_date",
            ""
        ).strip()

        # ----------------------------------------------------
        # VALIDATION
        # ----------------------------------------------------

        required_fields = {
            "Patient Name": patient_name,
            "Age": age_text,
            "Gender": gender,
            "Country": country,
            "Ethnicity": ethnicity,
            "Relationship": relationship,
            "Screening Date": screening_date
        }

        for field_name, value in required_fields.items():

            if not value:

                flash(
                    f"{field_name} is required.",
                    "error"
                )

                return render_template(
                    "patient_info.html"
                )

        try:

            age = int(age_text)

        except ValueError:

            flash(
                "Age must be a valid number.",
                "error"
            )

            return render_template(
                "patient_info.html"
            )

        # ----------------------------------------------------
        # QUESTIONS
        # ----------------------------------------------------

        answers = {}

        for i in range(1, 11):

            answer = request.form.get(
                f"q{i}",
                ""
            ).strip().lower()

            if answer not in (
                "yes",
                "no"
            ):

                flash(
                    f"Please answer question {i}.",
                    "error"
                )

                return render_template(
                    "patient_info.html"
                )

            answers[f"q{i}"] = answer

        # ----------------------------------------------------
        # SCORES
        # ----------------------------------------------------

        scores = calculate_scores(
            request.form
        )

        total_score, prediction, confidence = (
            calculate_result(scores)
        )

        # ----------------------------------------------------
        # SAVE TO DATABASE
        # ----------------------------------------------------

        conn = get_db()

        cursor = conn.execute(
            """
            INSERT INTO screenings
            (
                username,

                patient_name,
                age,
                gender,
                country,
                ethnicity,
                relationship,
                screening_date,

                q1,
                q2,
                q3,
                q4,
                q5,
                q6,
                q7,
                q8,
                q9,
                q10,

                A1_Score,
                A2_Score,
                A3_Score,
                A4_Score,
                A5_Score,
                A6_Score,
                A7_Score,
                A8_Score,
                A9_Score,
                A10_Score,

                result,
                prediction,
                confidence
            )
            VALUES
            (
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?
            )
            """,
            (
                session["username"],

                patient_name,
                age,
                gender,
                country,
                ethnicity,
                relationship,
                screening_date,

                answers["q1"],
                answers["q2"],
                answers["q3"],
                answers["q4"],
                answers["q5"],
                answers["q6"],
                answers["q7"],
                answers["q8"],
                answers["q9"],
                answers["q10"],

                scores["A1_Score"],
                scores["A2_Score"],
                scores["A3_Score"],
                scores["A4_Score"],
                scores["A5_Score"],
                scores["A6_Score"],
                scores["A7_Score"],
                scores["A8_Score"],
                scores["A9_Score"],
                scores["A10_Score"],

                total_score,
                prediction,
                confidence
            )
        )

        screening_id = cursor.lastrowid

        conn.commit()
        conn.close()

        # ----------------------------------------------------
        # SAVE LAST RESULT
        # ----------------------------------------------------

        session["last_screening_id"] = screening_id

        # ----------------------------------------------------
        # OPEN RESULT PAGE
        # ----------------------------------------------------

        return redirect(
            url_for(
                "result",
                screening_id=screening_id
            )
        )

    # ========================================================
    # GET = SHOW EMPTY SCREENING PAGE
    # ========================================================

    return render_template(
        "patient_info.html"
    )


# ============================================================
# RESULT
# ============================================================

@app.route("/result")
@app.route("/result/<int:screening_id>")
@login_required
def result(screening_id=None):

    # --------------------------------------------------------
    # If no ID supplied, use last result
    # --------------------------------------------------------

    if screening_id is None:

        screening_id = session.get(
            "last_screening_id"
        )

    if screening_id is None:

        flash(
            "No screening result found.",
            "error"
        )

        return redirect(
            url_for("screening")
        )

    # --------------------------------------------------------
    # Get result belonging to logged-in user
    # --------------------------------------------------------

    conn = get_db()

    row = conn.execute(
        """
        SELECT *
        FROM screenings
        WHERE id = ?
        AND username = ?
        """,
        (
            screening_id,
            session["username"]
        )
    ).fetchone()

    conn.close()

    if row is None:

        flash(
            "Screening result not found.",
            "error"
        )

        return redirect(
            url_for("screening")
        )

    # Convert sqlite Row to dictionary
    patient = row_to_dict(row)

    prediction = patient.get(
        "prediction",
        "Not Autistic"
    )

    confidence = patient.get(
        "confidence",
        0
    )

    return render_template(
        "result.html",
        patient=patient,
        prediction=prediction,
        confidence=confidence
    )


# ============================================================
# VIEW SCREENING
# ============================================================

@app.route(
    "/history"
)
@login_required
def history():

    return render_template(
        "history.html",
        predictions=get_user_screenings()
    )


@app.route(
    "/reports"
)
@login_required
def reports():

    return render_template(
        "reports.html",
        predictions=get_user_screenings()
    )


@app.route(
    "/about"
)
def about():

    return render_template(
        "about.html"
    )


@app.route(
    "/profile"
)
@login_required
def profile():

    conn = get_db()

    user = conn.execute(
        """
        SELECT *
        FROM users
        WHERE id = ?
        """,
        (session["user_id"],)
    ).fetchone()

    conn.close()

    if user is None:

        flash(
            "User profile not found.",
            "error"
        )

        return redirect(
            url_for("dashboard")
        )

    return render_template(
        "profile.html",
        user=row_to_dict(user)
    )


@app.route(
    "/face-scan"
)
@login_required
def face_scan():

    flash(
        "Face scan is under development. Please use Patient Screening.",
        "info"
    )

    return redirect(
        url_for("patient_info")
    )


@app.route(
    "/report/<int:patient_id>"
)
@login_required
def report(patient_id):

    conn = get_db()

    row = conn.execute(
        """
        SELECT *
        FROM screenings
        WHERE id = ?
        AND username = ?
        """,
        (
            patient_id,
            session["username"]
        )
    ).fetchone()

    conn.close()

    if row is None:

        flash(
            "Report not found.",
            "error"
        )

        return redirect(
            url_for("reports")
        )

    return render_template(
        "single_report.html",
        patient=row_to_dict(row)
    )


@app.route(
    "/delete/<int:patient_id>",
    methods=["POST"]
)
@login_required
def delete(patient_id):

    conn = get_db()

    conn.execute(
        """
        DELETE FROM screenings
        WHERE id = ?
        AND username = ?
        """,
        (
            patient_id,
            session["username"]
        )
    )

    conn.commit()
    conn.close()

    flash(
        "Report deleted successfully.",
        "success"
    )

    return redirect(
        url_for("reports")
    )


@app.route(
    "/screening/<int:screening_id>"
)
@login_required
def view_screening(screening_id):

    return redirect(
        url_for(
            "result",
            screening_id=screening_id
        )
    )


# ============================================================
# 404 ERROR
# ============================================================

@app.errorhandler(404)
def page_not_found(error):

    return render_template(
        "404.html"
    ), 404


# ============================================================
# 405 ERROR
# ============================================================

@app.errorhandler(405)
def method_not_allowed(error):

    return """
    <h1>Method Not Allowed</h1>
    <p>The requested method is not allowed for this URL.</p>
    """, 405


# ============================================================
# START APPLICATION
# ============================================================

if __name__ == "__main__":

    init_db()

    print("=" * 60)
    print("Autism Vision AI")
    print("=" * 60)
    print("Home:      http://127.0.0.1:5000/")
    print("Login:     http://127.0.0.1:5000/login")
    print("Register:  http://127.0.0.1:5000/register")
    print("Dashboard: http://127.0.0.1:5000/dashboard")
    print("Screening: http://127.0.0.1:5000/screening")
    print("=" * 60)

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )