"""Create fake bakery orders (with some odd and messy rows) in data/raw_orders.csv."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)  # same data on every run
PRICES = {"Bread Loaf": 3.0, "Croissant": 2.5, "Cake": 25.0, "Cupcake": 2.0, "Bagel": 1.5}
CUSTOMERS = [f"CUST{i:03d}" for i in range(1, 81)]

rows = []
for i in range(2400):
    product = str(rng.choice(list(PRICES)))
    date = pd.Timestamp("2026-01-01") + pd.Timedelta(days=int(rng.integers(0, 273)))
    rows.append({
        "order_id": f"ORD{i:05d}",
        "order_date": date.strftime("%Y-%m-%d"),
        "delivery_hour": int(rng.integers(6, 19)),
        "customer_id": str(rng.choice(CUSTOMERS)),
        "product": product,
        "quantity": int(rng.integers(1, 6 if product == "Cake" else 31)),
        "unit_price": PRICES[product],
        "distance_km": round(float(rng.uniform(0.5, 15)), 1),
        "odd_type": "none",
    })
df = pd.DataFrame(rows)

# Plant 120 odd orders (odd_type is only used to check our results)
kinds = ["huge_quantity", "wrong_price", "night_delivery", "far_delivery"]
for n, i in enumerate(rng.choice(len(df), 120, replace=False)):
    kind = kinds[n % 4]
    df.loc[i, "odd_type"] = kind
    if kind == "huge_quantity":
        df.loc[i, "quantity"] = int(rng.integers(100, 400))
    elif kind == "wrong_price":
        df.loc[i, "unit_price"] = round(df.loc[i, "unit_price"] * 0.2, 2)
    elif kind == "night_delivery":
        df.loc[i, "delivery_hour"] = int(rng.integers(0, 4))
    else:
        df.loc[i, "distance_km"] = round(float(rng.uniform(40, 90)), 1)

# Delivery area, delivery time and refunds (separate seed keeps other columns unchanged)
rng2 = np.random.default_rng(7)
d = df["distance_km"]
df["delivery_area"] = np.select([d <= 4, d <= 8, d <= 12, d <= 15],
                                ["Central", "North", "East", "West"], default="Outside area")
df["delivery_minutes"] = (12 + 2.5 * d + rng2.normal(0, 5, len(df))).clip(8).round().astype(int)
chance = np.where(df["odd_type"] == "none", 0.03, 0.25)
df["refunded"] = np.where(rng2.random(len(df)) < chance, "Yes", "No")

# Add mess to clean later: blanks, untidy text, duplicates
df.loc[rng.choice(len(df), 40, replace=False), "distance_km"] = np.nan
messy = rng.choice(len(df), 60, replace=False)
df.loc[messy, "product"] = " " + df.loc[messy, "product"].str.upper() + " "
df = pd.concat([df, df.sample(30, random_state=1)], ignore_index=True)

df.to_csv("data/raw_orders.csv", index=False)
print("Raw rows:", len(df))
