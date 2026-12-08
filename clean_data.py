"""Clean data/raw_orders.csv and save data/clean_orders.csv."""
import pandas as pd

df = pd.read_csv("data/raw_orders.csv")
df = df.drop_duplicates()
df["product"] = df["product"].str.strip().str.title()
df["distance_km"] = df["distance_km"].fillna(df["distance_km"].median())
df["order_date"] = pd.to_datetime(df["order_date"])
df["order_value"] = (df["quantity"] * df["unit_price"]).round(2)
df.to_csv("data/clean_orders.csv", index=False)
print("Clean rows:", len(df))
