def explain_feature(feature, value):
    if feature == "amount":
        return "Transaction amount is unusual"
    elif feature == "amount_sum_last_5":
        return "Recent spending pattern is stable"
    elif feature == "tx_count_last_5":
        return "Normal number of recent transactions"
    elif feature.startswith("category_"):
        cat = feature.replace("category_", "").replace("'", "")
        return f"Merchant category = {cat}"
    elif feature == "merchant_risk_score":
        return "Merchant has good fraud history"
    else:
        return feature.replace("_", " ").capitalize()
