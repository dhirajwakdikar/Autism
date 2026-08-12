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
# Safe Label Encoding
# =====================================

def safe_encode(encoder, value):

    value = str(value).strip()

    classes = [str(c).strip() for c in encoder.classes_]

    if value not in classes:
        raise ValueError(
            f"'{value}' is not supported.\n\nAvailable values:\n{classes}"
        )

    index = classes.index(value)

    return encoder.transform([encoder.classes_[index]])[0]


# =====================================
# Prediction Function
# =====================================

def predict_autism(data):

    data = data.copy()

    data["gender"] = safe_encode(
        encoders["gender"],
        data["gender"]
    )

    data["ethnicity"] = safe_encode(
        encoders["ethnicity"],
        data["ethnicity"]
    )

    data["jaundice"] = safe_encode(
        encoders["jaundice"],
        data["jaundice"]
    )

    data["austim"] = safe_encode(
        encoders["austim"],
        data["autism"]
    )

    data["contry_of_res"] = safe_encode(
        encoders["contry_of_res"],
        data["country_of_res"]
    )

    data["used_app_before"] = safe_encode(
        encoders["used_app_before"],
        data["used_app_before"]
    )

    data["relation"] = safe_encode(
        encoders["relation"],
        data["relation"]
    )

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