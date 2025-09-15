import requests
import time
import random

URL = "http://127.0.0.1:8000/predict"

while True:
    # Simulated sensor readings
    data = {
        "temperature": round(random.uniform(60, 100), 2),
        "vibration": round(random.uniform(0.01, 0.1), 4),
        "pressure": round(random.uniform(95, 110), 2)
        
    }

    try:
        response = requests.post(URL, json=data)
        print(f"Sent: {data} → Prediction: {response.json()}")
    except Exception as e:
        print("Error:", e)

    # wait 2 seconds before next reading
    time.sleep(2)
