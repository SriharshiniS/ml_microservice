import pandas as pd

df = pd.read_csv("datasets/sales.csv")

def forecast_sales(data):
    avg_sales = df["sales"].mean()

    return {
        "forecast": float(avg_sales * 1.1)
    }