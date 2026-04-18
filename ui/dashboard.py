import streamlit as st
import requests

st.title("📊 ML Dashboard")

st.subheader("Fraud Prediction")

amount = st.slider("Amount", 0, 10000)
freq = st.slider("Frequency", 1, 20)

if st.button("Predict"):
    res = requests.post(
        "http://localhost:8000/predict_fraud",
        json={"amount": amount, "frequency": freq}
    )
    st.write(res.json())

st.subheader("Loan Approval")

income = st.slider("Income", 10000, 100000)
score = st.slider("Credit Score", 300, 900)

if st.button("Check Loan"):
    res = requests.post(
        "http://localhost:8000/loan_approval",
        json={"income": income, "credit_score": score}
    )
    st.write(res.json())