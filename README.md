# Golden Crust Bakery: spotting odd delivery orders

Finds suspicious delivery orders before they cost money.

## Run it (Python 3.10+)
    pip install -r requirements.txt
    python generate_data.py
    python clean_data.py
    python flag_orders.py
    streamlit run dashboard.py

Exploration notebook: `notebooks/exploration.ipynb`

## Data (synthetic, not real bakery data)
9 months (Jan-Sep 2026), 2,400 orders after cleaning. 120 odd orders were planted:
huge quantity, very low price, night delivery, very far delivery.

## Cleaning
Removed 30 duplicates, fixed product name text, filled missing distance with the median,
added order_value.

## Results
| Method | Flagged | Planted odd orders found |
|---|---|---|
| Rules | 120 | 120 / 120 |
| Isolation Forest | 120 | 63 / 120 |

## Limits
The rules score is perfect because they target the same patterns that were planted.
Real orders will be harder. Thresholds should be checked with the bakery and real data.
The `odd_type` column is only for evaluation; rules and model do not use it.

## Exploratory analysis
Notebook: [notebooks/exploration.ipynb](notebooks/exploration.ipynb)

1. When do orders come in?
2. What do order values look like?
3. Which delivery areas are busiest?
4. How do refunds and delivery times vary?

Added columns: delivery_area (based on distance), delivery_minutes and refunded (all synthetic).
The data was built with higher refund chances for planted odd orders.
