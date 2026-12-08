"""Flag suspicious orders with simple rules and an Isolation Forest model."""
import pandas as pd
from sklearn.ensemble import IsolationForest

df = pd.read_csv("data/clean_orders.csv")
usual_price = df.groupby("product")["unit_price"].transform("median")

rules = {
    "Very large quantity": df["quantity"] > 50,
    "Price much lower than usual": df["unit_price"] < 0.5 * usual_price,
    "Night delivery": df["delivery_hour"] < 5,
    "Very far delivery": df["distance_km"] > 25,
}
df["reason"] = ""
for name, hit in rules.items():
    df.loc[hit, "reason"] += name + "; "
df["rule_flag"] = df["reason"] != ""

features = df[["quantity", "unit_price", "delivery_hour", "distance_km", "order_value"]]
model = IsolationForest(contamination=0.05, random_state=42)
df["model_flag"] = model.fit_predict(features) == -1
df.to_csv("data/flagged_orders.csv", index=False)

truth = df["odd_type"] != "none"
for col in ["rule_flag", "model_flag"]:
    found = (df[col] & truth).sum()
    print(f"{col}: flagged {df[col].sum()}, found {found}/{truth.sum()} planted odd orders, "
          f"precision {found / df[col].sum():.0%}")
