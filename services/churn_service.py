import pandas as pd

df = pd.read_csv("datasets/churn.csv")

def predict_churn(customer):
    usage = customer["usage"]

    if usage < df["usage"].median():
        return {"churn": True}

    return {"churn": False}