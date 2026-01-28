import pandas as pd
import os
import joblib
from src.features.feature_builder import build_features
from src.inference.decision import make_decision
from src.inference.explanations import explain_feature

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ARTIFACTS_DIR = os.path.join(BASE_DIR, "models", "artifacts")

model = joblib.load(os.path.join(ARTIFACTS_DIR, "lgb_fraud_model.pkl"))
explainer = joblib.load(os.path.join(ARTIFACTS_DIR, "explainer.pkl"))
feature_names = joblib.load(os.path.join(ARTIFACTS_DIR, "feature_names.pkl"))

def predict_transaction(raw_tx: dict, history_df: pd.DataFrame):
    features = build_features(raw_tx, history_df)
    df = pd.DataFrame([features])

    df = df.reindex(columns=feature_names, fill_value=0)
    df = df.apply(pd.to_numeric, errors="coerce").fillna(0)
    print("Model expects:", len(feature_names))
    print("We built:", len(df.columns))
    print(df.columns)

    prob = model.predict(df)[0]
    THRESHOLD = 0.05
    is_fraud = int(prob >= THRESHOLD)

    
    risk_level, action = make_decision(prob)

    shap_values = explainer.shap_values(df)
    if isinstance(shap_values, list):
        shap_values = shap_values[0]

    top_features = sorted(
        zip(feature_names, shap_values[0]),
        key=lambda x: abs(x[1]),
        reverse=True
    )[:5]

    reasons = []
    for feat, val in top_features:
        explanation = explain_feature(feat, val)
        if val > 0:
            reasons.append(f"⬆ Risk increased: {explanation}")
        else:
            reasons.append(f"⬇ Risk reduced: {explanation}")
    print("Fraud prob:", prob)
    print(top_features)


    return {
        "fraud_probability": float(prob),
        "is_fraud": is_fraud,
        "risk_level": risk_level,
        "recommended_action": action,
        "reasons": reasons
    }
