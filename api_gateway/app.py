from fastapi import FastAPI, Depends
from api_gateway.auth import verify_token
from api_gateway.security import verify_api_key
from services.ml_services import predict_router

app = FastAPI(title="Unified ML Microservices API")

# ---------------- ROOT CHECK ----------------
@app.get("/")
def home():
    return {"message": "ML Microservices API Running"}

# ---------------- SINGLE SMART PREDICT API ----------------
@app.post("/predict")
def predict(data: dict):
    return predict_router(data)

# ---------------- OPTIONAL SECURED ROUTES ----------------
@app.post("/secure-predict")
def secure_predict(
    data: dict,
    token: str = Depends(verify_token)
):
    return predict_router(data)