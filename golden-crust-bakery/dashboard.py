import pandas as pd
import streamlit as st

st.title("Golden Crust Bakery: Suspicious Orders")
df = pd.read_csv("data/flagged_orders.csv")
method = st.radio("Flag method", ["Rules", "Model", "Both agree"], horizontal=True)
mask = {"Rules": df.rule_flag, "Model": df.model_flag,
        "Both agree": df.rule_flag & df.model_flag}[method]
flagged = df[mask]

a, b, c = st.columns(3)
a.metric("All orders", len(df))
b.metric("Flagged", len(flagged))
c.metric("Flagged value", f"{flagged.order_value.sum():,.0f}")
st.bar_chart(flagged["product"].value_counts())
st.dataframe(flagged.drop(columns="odd_type"))
