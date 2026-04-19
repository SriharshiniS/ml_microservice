import pandas as pd

df = pd.read_csv("datasets/fraud.csv")

def detect_fraud(data):
    amount = data["amount"]

    if amount > df["amount"].median():
        return {"fraud": True, "risk": "HIGH"}

    return {"fraud": False, "risk": "LOW"}