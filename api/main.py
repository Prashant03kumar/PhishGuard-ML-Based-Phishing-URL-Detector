from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np
from api.feature_extraction import extract_features
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model + scaler
model = joblib.load("model/phishing_rf_42.pkl")
scaler = joblib.load("model/scaler.pkl")
threshold = 0.41     # Your optimal threshold

class URLInput(BaseModel):
    url: str

@app.post("/predict")
async def predict(data: URLInput):
    url = data.url
    
    # Extract features
    features = extract_features(url)
    if features is None:
        return {"error": "Failed to extract features"}

    # Scale features
    scaled = scaler.transform(features)

    # Predict (risk score first)
    risk = model.predict_proba(scaled)[0][1]  # probability of phishing

    # Threshold decision
    prediction = 1 if risk > threshold else 0

    return {
        "url": url,
        "risk_score": round(float(risk), 4),
        "prediction": "Phishing" if prediction == 1 else "Safe",
        "is_phishing": bool(prediction)
    }
