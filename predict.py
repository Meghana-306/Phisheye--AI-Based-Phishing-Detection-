import joblib
import numpy as np
import sys
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(BASE_DIR)

from features.url_features import features_to_vector

MODEL = joblib.load(os.path.join(BASE_DIR, "models", "xgb_model.pkl"))

def predict_url(url: str) -> dict:
    features = np.array(features_to_vector(url)).reshape(1, -1)
    prob_phishing = MODEL.predict_proba(features)[0][1]
    label = "phishing" if prob_phishing >= 0.5 else "legitimate"
    if prob_phishing >= 0.8:
        risk = "high"
    elif prob_phishing >= 0.5:
        risk = "medium"
    else:
        risk = "low"
    return {
        "url": url,
        "label": label,
        "confidence": round(float(prob_phishing), 4),
        "risk_level": risk
    }

if __name__ == "__main__":
    test_urls = [
        "https://www.google.com",
        "https://www.github.com",
        "https://www.amazon.com",
        "http://login-secure.verify-account.tk/paypal/update?user=1",
        "http://192.168.1.1/banking/confirm-password",
        "http://secure-login.verify.paypal.account.update.tk/signin",
        "http://www.ebay.com.account-suspended.xyz/login?confirm=1",
    ]
    print("="*65)
    print("  PHISHING DETECTOR - URL SCANNER")
    print("="*65)
    for url in test_urls:
        result = predict_url(url)
        if result["label"] == "phishing":
            icon = "PHISHING"
            bar = "X"
        else:
            icon = "SAFE    "
            bar = "OK"
        print(f"[{bar}] {icon} | {result['confidence']*100:.1f}% | Risk: {result['risk_level'].upper():<6} | {url}")
    print("="*65)