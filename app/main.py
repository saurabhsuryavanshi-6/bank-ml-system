from fastapi import FastAPI
from app.schemas import FraudRequest, LoanRequest
from app.model_loader import load_models
from app.logger import logger
import numpy as np

app = FastAPI(title="Bank ML System")

fraud_model, loan_model = load_models()

@app.get("/")
def home():
    return {"status": "Running"}

@app.post("/predict_fraud")
def predict_fraud(data: FraudRequest):
    try:
        features = np.array([[data.amount, data.frequency]])
        pred = fraud_model.predict(features)[0]
        return {"fraud": int(pred)}
    except Exception as e:
        logger.error(str(e))
        return {"error": str(e)}

@app.post("/loan_approval")
def loan_approval(data: LoanRequest):
    features = np.array([[data.income, data.credit_score]])
    pred = loan_model.predict(features)[0]
    return {"approved": int(pred)}