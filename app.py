from fastapi import FastAPI
import pandas as pd
import joblib
import os

app = FastAPI()

MODEL_PATH = "fault_detection_model.pkl"

# Try loading model
if os.path.exists(MODEL_PATH):
    model = joblib.load(MODEL_PATH)
    print("✅ Model loaded successfully.")
else:
    model = None
    print("⚠️ No trained model found! Please train and save it first in your notebook.")

@app.get("/")
def home():
    return {"message": "Industrial Fault Detection API is running!"}

@app.post("/predict")
def predict(data: dict):
    if model is None:
        return {"error": "No model available. Train and save fault_detection_model.pkl first."}
    
    # Convert input dict to dataframe
    df = pd.DataFrame([data])

    # Make prediction
    prediction = model.predict(df)[0]

    return {
        "input_data": data,
        "prediction": int(prediction)
    }
