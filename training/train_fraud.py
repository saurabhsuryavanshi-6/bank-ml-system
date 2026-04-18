import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

# Dummy data
data = pd.DataFrame({
    "amount": [100, 2000, 5000, 50],
    "frequency": [1, 10, 20, 1],
    "is_fraud": [0, 1, 1, 0]
})

X = data[["amount", "frequency"]]
y = data["is_fraud"]

# ✅ MODEL DEFINE
model = RandomForestClassifier()
model.fit(X, y)

# ✅ SAVE MODEL (fixed path)
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
model_dir = os.path.join(BASE_DIR, "models")

os.makedirs(model_dir, exist_ok=True)

model_path = os.path.join(model_dir, "fraud_model.pkl")

joblib.dump(model, model_path)

print("✅ Saved at:", model_path)