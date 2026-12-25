import pandas as pd
import streamlit as st

st.set_page_config(page_title="Sales dashboard", layout="wide")
df = pd.read_csv("regional_sales.csv")          # made-up data for teaching

with st.sidebar:
    st.header("Filters")
    regions = st.multiselect("Region", sorted(df["region"].unique()), default=sorted(df["region"].unique()))
    product = st.selectbox("Product", ["All"] + sorted(df["product"].unique()))

view = df[df["region"].isin(regions)]
if product != "All":
    view = view[view["product"] == product]

st.title("Sales dashboard")
if view.empty:
    st.info("Choose at least one region.")
    st.stop()

left, middle, right = st.columns(3)
left.metric("Revenue", f"Rs {view['revenue'].sum() / 1e7:.2f} crore")
middle.metric("Units", f"{view['units'].sum():,}")
right.metric("Profit margin", f"{view['profit'].sum() / view['revenue'].sum():.1%}")

trend, detail = st.tabs(["Trend", "Detail"])
with trend:
    st.line_chart(view.groupby("month")["revenue"].sum())
with detail:
    st.dataframe(view, hide_index=True)

with st.expander("Where does this data come from?"):
    st.write("The data is made up for teaching. Margin = profit ÷ revenue for the rows you selected.")
