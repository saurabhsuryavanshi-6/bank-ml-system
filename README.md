# 🏦 Bank ML System

## Features
- Fraud Detection (Real-time)
- Loan Approval System
- FastAPI Backend
- Streamlit UI
- Kafka Streaming
- Docker Deployment
- CI/CD Ready

## Run

### Start API
uvicorn app.main:app --reload

### Start UI
streamlit run ui/app.py

## Docker
docker-compose -f docker/docker-compose.yml up