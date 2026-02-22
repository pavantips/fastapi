from fastapi import FastAPI
from pydantic import BaseModel
import joblib

app = FastAPI(title="House Price Prediction API")

# Load model once at startup
model = joblib.load("house_price_model.joblib")

# Define input schema
class HouseInput(BaseModel):
    rooms: int
    age: float
    distance: float

# Prediction endpoint
@app.post("/predict")
def predict_price(data: HouseInput):
    features = [[
        data.rooms,
        data.age,
        data.distance
    ]]
    
    prediction = model.predict(features)
    
    return {
        "predicted_price": round(prediction[0], 2)
    }

# Health check endpoint
@app.get("/health")
def health():
    return {"status": "ok"}
