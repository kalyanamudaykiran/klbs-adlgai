import json
import pandas as pd
import streamlit as st
from model import predict

info = json.load(open("model_info.json"))
st.title("Who should we call this week?")
file = st.file_uploader("Customer list (CSV)", type="csv")
df = pd.read_csv(file) if file else pd.read_csv("churn.csv").head(200)
if not file:
    st.caption("Showing 200 sample customers.")
missing = [c for c in info["features"] if c not in df.columns]
if missing:
    st.error("Missing columns: " + ", ".join(missing))
    st.stop()
df["risk"] = predict(df[info["features"]].values).round(3)
calls = st.slider("Calls you can make", 5, 100, 20)
top = df.drop(columns="churned", errors="ignore").nlargest(calls, "risk")
st.dataframe(top, hide_index=True)
st.download_button("Download the call list", top.to_csv(index=False), "call_list.csv")
st.caption(f"AUC {info['auc']} on {info['test_customers']} customers the model had not seen.")
