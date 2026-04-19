import pandas as pd
import random
import numpy as np

import os
os.makedirs("datasets", exist_ok=True)

# ---------------- Recommendation ----------------
rec = []
for u in range(1, 6):
    for i in ["A","B","C","D"]:
        rec.append([u, i, random.randint(1,5)])

pd.DataFrame(rec, columns=["user","item","rating"]).to_csv("datasets/recommendation.csv", index=False)

# ---------------- Fraud ----------------
fraud = []
for i in range(1000):
    amount = random.randint(10, 20000)
    label = 1 if amount > 12000 else 0
    fraud.append([amount, label])

pd.DataFrame(fraud, columns=["amount","fraud"]).to_csv("datasets/fraud.csv", index=False)

# ---------------- Churn ----------------
churn = []
for i in range(1000):
    usage = random.randint(1,100)
    label = 1 if usage < 30 else 0
    churn.append([usage, label])

pd.DataFrame(churn, columns=["usage","churn"]).to_csv("datasets/churn.csv", index=False)

# ---------------- Sales ----------------
dates = pd.date_range("2024-01-01", periods=100)
sales = np.random.randint(100, 500, size=100)

pd.DataFrame({"date": dates, "sales": sales}).to_csv("datasets/sales.csv", index=False)

print("All datasets created successfully!")