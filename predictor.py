import os
import pickle
import pandas as pd

# =====================================
# Load Model
# =====================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(BASE_DIR, "models", "best_model.pkl")
ENCODER_PATH = os.path.join(BASE_DIR, "models", "encoders.pkl")

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

with open(ENCODER_PATH, "rb") as f:
    encoders = pickle.load(f)


# =====================================
# Prediction Function
# =====================================

def predict_autism(data):

    data = data.copy()

    # Encode Gender
    data["gender"] = encoders["gender"].transform([data["gender"]])[0]

    # Encode Ethnicity
    data["ethnicity"] = encoders["ethnicity"].transform([data["ethnicity"]])[0]

    # Encode Jaundice
    data["jaundice"] = encoders["jaundice"].transform([data["jaundice"]])[0]

    # IMPORTANT
    data["austim"] = encoders["austim"].transform([data["autism"]])[0]

    # IMPORTANT
    data["contry_of_res"] = encoders["contry_of_res"].transform([data["country_of_res"]])[0]

    data["used_app_before"] = encoders["used_app_before"].transform(
        [data["used_app_before"]]
    )[0]

    data["relation"] = encoders["relation"].transform([data["relation"]])[0]

    columns = [
        "A1_Score",
        "A2_Score",
        "A3_Score",
        "A4_Score",
        "A5_Score",
        "A6_Score",
        "A7_Score",
        "A8_Score",
        "A9_Score",
        "A10_Score",
        "age",
        "gender",
        "ethnicity",
        "jaundice",
        "austim",
        "contry_of_res",
        "used_app_before",
        "result",
        "relation"
    ]

    input_df = pd.DataFrame(
        [[data[col] for col in columns]],
        columns=columns
    )

    prediction = model.predict(input_df)[0]

    confidence = None

    if hasattr(model, "predict_proba"):
        confidence = model.predict_proba(input_df)[0].max()

    return prediction, confidence