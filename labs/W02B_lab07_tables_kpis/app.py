import pandas as pd
import streamlit as st

st.title("Sales review 2026")
df = pd.read_csv("regional_sales.csv")          # made-up data for teaching

months = sorted(df["month"].unique())
now = df[df["month"] == months[-1]]
before = df[df["month"] == months[-2]]

st.header(f"Key numbers for {months[-1]}")


def show_metric(label, column):
    current, previous = now[column].sum(), before[column].sum()
    st.metric(label, f"Rs {current:,.0f}", f"{current / previous - 1:.1%} on last month")


show_metric("Revenue", "revenue")
show_metric("Profit", "profit")

st.header("Revenue by region")
by_region = now.groupby("region", as_index=False)[["units", "revenue", "profit"]].sum()
st.table(by_region)

st.header("All rows")
st.dataframe(df, hide_index=True)
