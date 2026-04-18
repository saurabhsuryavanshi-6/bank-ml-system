import streamlit as st
import requests

st.title("🏦 Bank ML System")

option = st.selectbox("Choose Service", ["Fraud Detection", "Loan Approval"])

if option == "Fraud Detection":
    amount = st.number_input("Transaction Amount")
    freq = st.number_input("Frequency")

    if st.button("Check Fraud"):
        res = requests.post(
            "http://localhost:8000/predict_fraud",
            json={"amount": amount, "frequency": int(freq)}
        )
        st.write(res.json())

else:
    income = st.number_input("Income")
    score = st.number_input("Credit Score")

    if st.button("Check Loan"):
        res = requests.post(
            "http://localhost:8000/loan_approval",
            json={"income": income, "credit_score": int(score)}
        )
        st.write(res.json())