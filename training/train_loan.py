import pandas as pd
from sklearn.linear_model import LogisticRegression
import joblib
import os

data = pd.DataFrame({
    "income": [30000, 50000, 70000, 20000],
    "credit_score": [600, 750, 800, 500],
    "approved": [0, 1, 1, 0]
})

X = data[["income", "credit_score"]]
y = data["approved"]

# ✅ MODEL DEFINE
model = LogisticRegression()
model.fit(X, y)

# ✅ SAVE MODEL
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
model_dir = os.path.join(BASE_DIR, "models")

os.makedirs(model_dir, exist_ok=True)

model_path = os.path.join(model_dir, "loan_model.pkl")

joblib.dump(model, model_path)

print("✅ Saved at:", model_path)