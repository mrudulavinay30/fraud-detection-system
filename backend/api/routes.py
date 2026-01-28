from flask import Blueprint, request, jsonify
import pandas as pd
from src.inference.predict import predict_transaction
from src.db.history_db import get_history, add_transaction

api = Blueprint("api", __name__)

@api.route("/predict", methods=["POST"])
def predict():
    data = request.json
    customer_id = data["customer_id"]

    # 1️⃣ Get persistent history from DB
    history_df = get_history(customer_id)

    # 2️⃣ Predict based on history
    result = predict_transaction(data, history_df)

    # 3️⃣ Append current transaction to DB
    add_transaction(data)

    print("FULL RESPONSE:", result)
    return jsonify(result)
