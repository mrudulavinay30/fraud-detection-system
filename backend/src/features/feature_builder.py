import pandas as pd
from datetime import datetime
import joblib
import os

# ---------------- PATHS ----------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ARTIFACTS_DIR = os.path.join(BASE_DIR, "models", "artifacts")

customer_encoder = joblib.load(os.path.join(ARTIFACTS_DIR, "customer_encoder.pkl"))
merchant_encoder = joblib.load(os.path.join(ARTIFACTS_DIR, "merchant_encoder.pkl"))
category_encoder = joblib.load(os.path.join(ARTIFACTS_DIR, "category_encoder.pkl"))

merchant_risk_map = joblib.load(os.path.join(ARTIFACTS_DIR, "merchant_risk_map.pkl"))
category_risk_map = joblib.load(os.path.join(ARTIFACTS_DIR, "category_risk_map.pkl"))

# ---------------- SAFE ENCODER ----------------
def safe_transform(encoder, value):
    value = str(value)
    if value in encoder.classes_:
        return encoder.transform([value])[0]
    else:
        return 0

# ---------------- AGE MAP ----------------
AGE_MAP = {
    "0-18": 1,
    "19-25": 2,
    "26-35": 3,
    "36-45": 4,
    "46-55": 5,
    "56-65": 6,
    "65+": 7
}

# ---------------- MAIN FUNCTION ----------------
def build_features(raw_tx: dict, history_df: pd.DataFrame):
    features = {}

    # ---------- TIME ----------
    tx_time = datetime.fromisoformat(raw_tx["timestamp"])
    features["step"] = tx_time.hour

    # ---------- RAW ----------
    features["amount"] = float(raw_tx["amount"])
    features["age"] = AGE_MAP[raw_tx["age_group"]]

    features["zipcodeOri"] = int(raw_tx["zipcodeOri"])
    features["zipMerchant"] = int(raw_tx["zipMerchant"])

    # ---------- ENCODED IDS ----------
    features["customer"] = safe_transform(customer_encoder, raw_tx["customer_id"])
    features["merchant"] = safe_transform(merchant_encoder, raw_tx["merchant_id"])
    features["category"] = safe_transform(category_encoder, raw_tx["category"])

    # ---------- BEHAVIOR ----------
    if history_df.empty:
        features["tx_count_last_5"] = 0
        features["amount_sum_last_5"] = 0
        features["time_since_last_tx"] = 999
        features["is_new_merchant"] = 1
    else:
        last_5 = history_df.tail(5).copy()
        last_5["timestamp"] = pd.to_datetime(last_5["timestamp"])

        features["tx_count_last_5"] = len(last_5)
        features["amount_sum_last_5"] = last_5["amount"].sum()

        features["time_since_last_tx"] = (
            (tx_time - last_5.iloc[-1]["timestamp"]).total_seconds() / 3600
        )

        features["is_new_merchant"] = int(
            raw_tx["merchant_id"] not in last_5["merchant_id"].astype(str).values
        )

    # ---------- RISK MAPS ----------
    features["merchant_risk_score"] = merchant_risk_map.get(raw_tx["merchant_id"], 0)
    features["category_risk_score"] = category_risk_map.get(raw_tx["category"], 0)

    # ---------- GENDER ----------
    features["gender_'F'"] = int(raw_tx["gender"] == "F")
    features["gender_'M'"] = int(raw_tx["gender"] == "M")
    features["gender_'U'"] = int(raw_tx["gender"] == "U")

    return features
