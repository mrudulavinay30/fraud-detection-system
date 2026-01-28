def make_decision(prob):
    if prob >= 0.07:
        return "HIGH", "BLOCK"
    elif prob >= 0.009:
        return "MEDIUM", "OTP_VERIFICATION"
    else:
        return "LOW", "ALLOW"
