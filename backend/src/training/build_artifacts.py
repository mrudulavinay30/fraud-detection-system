import pandas as pd
import joblib
import os
from sklearn.preprocessing import LabelEncoder

# Base directory = backend/
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

DATA_PATH = os.path.join(BASE_DIR, "data", "raw", "banksim.csv")
ARTIFACTS_DIR = os.path.join(BASE_DIR, "models", "artifacts")

os.makedirs(ARTIFACTS_DIR, exist_ok=True)

print("📂 Loading data from:", DATA_PATH)

# Load training data
df = pd.read_csv(DATA_PATH)

# ------------------ ENCODERS ------------------
customer_encoder = LabelEncoder()
merchant_encoder = LabelEncoder()
category_encoder = LabelEncoder()

df["customer_enc"] = customer_encoder.fit_transform(df["customer"])
df["merchant_enc"] = merchant_encoder.fit_transform(df["merchant"])
df["category_enc"] = category_encoder.fit_transform(df["category"])

joblib.dump(customer_encoder, os.path.join(ARTIFACTS_DIR, "customer_encoder.pkl"))
joblib.dump(merchant_encoder, os.path.join(ARTIFACTS_DIR, "merchant_encoder.pkl"))
joblib.dump(category_encoder, os.path.join(ARTIFACTS_DIR, "category_encoder.pkl"))

print("✅ Encoders saved")

# ------------------ RISK MAPS ------------------
merchant_risk_map = df.groupby("merchant")["fraud"].mean().to_dict()
category_risk_map = df.groupby("category")["fraud"].mean().to_dict()

joblib.dump(merchant_risk_map, os.path.join(ARTIFACTS_DIR, "merchant_risk_map.pkl"))
joblib.dump(category_risk_map, os.path.join(ARTIFACTS_DIR, "category_risk_map.pkl"))

print("✅ Risk maps saved")

# ------------------ FEATURE NAMES ------------------
feature_names = [
    "step", "customer", "age", "zipcodeOri",
    "merchant", "zipMerchant", "category", "amount",
    "tx_count_last_5", "amount_sum_last_5", "time_since_last_tx",
    "is_new_merchant", "merchant_risk_score", "category_risk_score",
    "gender_'F'", "gender_'M'", "gender_'U'"
]

joblib.dump(feature_names, os.path.join(ARTIFACTS_DIR, "feature_names.pkl"))

print("✅ Feature names saved")
print("🎯 All artifacts built successfully")
