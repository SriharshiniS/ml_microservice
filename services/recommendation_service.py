import pandas as pd

df = pd.read_csv("datasets/recommendation.csv")

def recommend(user):
    user_id = user["id"]

    user_data = df[df["user"] == user_id]

    if user_data.empty:
        return {"message": "No data found"}

    top_items = user_data.sort_values("rating", ascending=False)["item"].tolist()

    return {"user": user_id, "recommendations": top_items}