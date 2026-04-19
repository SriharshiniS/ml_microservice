import pandas as pd

# Load datasets
rec_df = pd.read_csv("datasets/recommendation.csv")
fraud_df = pd.read_csv("datasets/fraud.csv")
churn_df = pd.read_csv("datasets/churn.csv")
sales_df = pd.read_csv("datasets/sales.csv")


def predict_router(data: dict):

    # ---------------- RECOMMENDATION ----------------
    if "user_id" in data:
        user = data["user_id"]

        items = rec_df[rec_df["user"] == user]

        if items.empty:
            return {"service": "recommendation", "result": []}

        result = items.sort_values("rating", ascending=False)["item"].tolist()

        return {"service": "recommendation", "result": result}


    # ---------------- FRAUD ----------------
    if "amount" in data:
        amount = data["amount"]

        threshold = fraud_df["amount"].median()

        return {
            "service": "fraud",
            "fraud": amount > threshold,
            "risk": "HIGH" if amount > threshold else "LOW"
        }


    # ---------------- CHURN ----------------
    if "usage" in data:
        usage = data["usage"]

        threshold = churn_df["usage"].median()

        return {
            "service": "churn",
            "churn": usage < threshold
        }


    # ---------------- FORECAST ----------------
    if "past_sales" in data:
        avg = sales_df["sales"].mean()

        return {
            "service": "forecast",
            "forecast": float(avg * 1.1)
        }


    return {"error": "Invalid input format"}