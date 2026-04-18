import joblib

def load_models():
    fraud = joblib.load("models/fraud_model.pkl")
    loan = joblib.load("models/loan_model.pkl")
    return fraud, loan