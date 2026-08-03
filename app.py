from flask import Flask, render_template, request, redirect, url_for
from predictor import predict_autism
from database import save_prediction, get_predictions

app = Flask(__name__)
app.secret_key = "autism_secret_key"

# ==========================================
# Home Page
# ==========================================
@app.route("/")
def home():
    return render_template("home.html")


# ==========================================
# Login
# ==========================================
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        # Authentication can be added later
        return redirect(url_for("dashboard"))

    return render_template("login.html")


# ==========================================
# Register
# ==========================================
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":
        # Registration logic can be added later
        return redirect(url_for("login"))

    return render_template("register.html")


# ==========================================
# Dashboard
# ==========================================
@app.route("/dashboard")
def dashboard():

    predictions = get_predictions()

    total_predictions = len(predictions)

    total_reports = len(predictions)

    recent_predictions = predictions[:5]

    return render_template(
        "dashboard.html",
        total_predictions=total_predictions,
        total_reports=total_reports,
        recent_predictions=recent_predictions
    )


# ==========================================
# Face Scan
# ==========================================
@app.route("/face_scan")
def face_scan():
    return render_template("face_scan.html")


# ==========================================
# Patient Screening
# ==========================================
@app.route("/patient_info")
def patient_info():
    return render_template("patient_info.html")


# ==========================================
# Prediction
# ==========================================
@app.route("/predict", methods=["POST"])
def predict():

    try:

        patient_data = {

            "patient_name": request.form["patient_name"],

            "A1_Score": int(request.form["A1_Score"]),
            "A2_Score": int(request.form["A2_Score"]),
            "A3_Score": int(request.form["A3_Score"]),
            "A4_Score": int(request.form["A4_Score"]),
            "A5_Score": int(request.form["A5_Score"]),
            "A6_Score": int(request.form["A6_Score"]),
            "A7_Score": int(request.form["A7_Score"]),
            "A8_Score": int(request.form["A8_Score"]),
            "A9_Score": int(request.form["A9_Score"]),
            "A10_Score": int(request.form["A10_Score"]),

            "age": int(request.form["age"]),

            "gender": request.form["gender"],
            "ethnicity": request.form["ethnicity"],
            "jaundice": request.form["jaundice"],
            "autism": request.form["autism"],
            "country_of_res": request.form["country_of_res"],
            "used_app_before": request.form["used_app_before"],

            "result": int(request.form["result"]),

            "relation": request.form["relation"]

        }

        prediction, confidence = predict_autism(patient_data)

        save_prediction(
            patient_data=patient_data,
            prediction=prediction,
            confidence=confidence
        )

        return render_template(
            "result.html",
            patient=patient_data,
            prediction=prediction,
            confidence=round(confidence * 100, 2) if confidence else None
        )

    except Exception as e:

        return f"""
        <h2>Prediction Error</h2>
        <hr>
        <p>{e}</p>
        """


# ==========================================
# History
# ==========================================
@app.route("/history")
def history():

    predictions = get_predictions()

    return render_template(
        "history.html",
        predictions=predictions
    )


# ==========================================
# Reports
# ==========================================
@app.route("/reports")
def reports():

    predictions = get_predictions()

    return render_template(
        "reports.html",
        predictions=predictions
    )


# ==========================================
# About
# ==========================================
@app.route("/about")
def about():
    return render_template("about.html")


# ==========================================
# Logout
# ==========================================
@app.route("/logout")
def logout():
    return redirect(url_for("login"))


# ==========================================
# Run Application
# ==========================================
if __name__ == "__main__":
    app.run(debug=True)