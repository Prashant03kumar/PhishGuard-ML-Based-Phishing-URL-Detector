import joblib
from api.feature_extraction import extract_features

# Load Model & Scaler
model = joblib.load("model/phishing_rf_42.pkl")
scaler = joblib.load("model/scaler.pkl")

THRESHOLD = 0.41  # Optimal threshold found from ROC curve

urls = [
    "https://www.google.com",
    "https://www.facebook.com",
    "https://www.icicibank.com",
    "http://free-gift-card-reward.xyz/login",
    "http://verify-paypal-account-security.com",
    "http://malware-testing-site.123"
]

for url in urls:
    f = extract_features(url)
    scaled = scaler.transform(f)

    proba = model.predict_proba(scaled)[0][1]  # phishing probability
    pred = 1 if proba >= THRESHOLD else 0

    label = "Phishing ❌" if pred == 1 else "Safe ✔"
    print(f"{url}  =>  {label}  (Risk: {proba:.2f})")
