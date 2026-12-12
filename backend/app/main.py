
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import joblib
from app.api.ai import router as ai_router

from app.schemas import DeliveryRequest

app = FastAPI(
    title="SkyDawn Intelligent Delivery AI",
    description="AI-powered logistics prediction system",
    version="1.0.0"
)

# Allow ReactJS frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load trained models
time_model = joblib.load("models/time_model.pkl")
cost_model = joblib.load("models/cost_model.pkl")
delay_model = joblib.load("models/delay_model.pkl")

cluster_data = joblib.load("models/cluster_model.pkl")

cluster_model = cluster_data["model"]
cluster_scaler = cluster_data["scaler"]

# Register AI router
app.include_router(ai_router)

@app.get("/")
def home():

    return {
        "message": "Welcome to SkyDawn Intelligent Delivery AI"
    }

@app.get("/api/health")
def health():

    return {
        "status": "running",
        "application": "SkyDawn AI"
    }

@app.post("/api/predict")
def predict(request: DeliveryRequest):

    input_data = pd.DataFrame([{
        "distance": request.distance,
        "weight": request.weight,
        "vehicle": request.vehicle,
        "traffic": request.traffic,
        "weather": request.weather
    }])

    # Delivery time prediction
    predicted_time = time_model.predict(input_data)[0]

    # Delivery cost prediction
    predicted_cost = cost_model.predict(input_data)[0]

    # Delay classification
    delay_prediction = int(
        delay_model.predict(input_data)[0]
    )

    delay_probability = float(
        delay_model.predict_proba(input_data)[0][
            list(delay_model.classes_).index(1)
        ]
    )

    # Vehicle/delivery grouping
    cluster_input = pd.DataFrame([{
        "distance": request.distance,
        "weight": request.weight
    }])

    scaled_input = cluster_scaler.transform(cluster_input)

    cluster = int(
        cluster_model.predict(scaled_input)[0]
    )

    return {
        "delivery_time": round(float(predicted_time), 2),
        "delivery_cost": round(float(predicted_cost), 2),
        "delay_status": (
            "Delayed" if delay_prediction == 1 else "On Time"
        ),
        "delay_probability": round(delay_probability * 100, 2),
        "delivery_cluster": cluster
    }