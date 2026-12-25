import json
import pandas as pd
import streamlit as st
from model import predict

st.set_page_config(page_title="Churn helper", layout="wide")
info = json.load(open("model_info.json"))
FEATURES = info["features"]

st.title("Who should we call this week?")
one, many, about = st.tabs(["One customer", "Customer list", "About the model"])

with one:
    a, b = st.columns(2)
    row = [a.slider("Months with us", 1, 72, 6), a.slider("Monthly charge (Rs)", 250, 1800, 900, step=50),
           a.slider("Support calls", 0, 9, 2), b.slider("Late payments", 0, 6, 0),
           int(b.checkbox("Yearly contract")), int(b.checkbox("Uses our app", value=True))]
    risk = float(predict([row])[0])
    st.metric("Chance of leaving", f"{risk:.0%}")
    st.write("Call this week." if risk > 0.35 else "No call needed now.")

with many:
    file = st.file_uploader("Upload a customer list (CSV)", type="csv")
    if file:
        df = pd.read_csv(file)
        missing = [c for c in FEATURES if c not in df.columns]
        if missing:
            st.error("Missing columns: " + ", ".join(missing))
        elif df[FEATURES].isna().any().any() or not all(pd.api.types.is_numeric_dtype(df[c]) for c in FEATURES):
            st.error("Some cells are empty or are not numbers. Please correct the file.")
        else:
            df["risk"] = predict(df[FEATURES].values).round(3)
            top = st.number_input("How many calls can you make?", 1, len(df), min(50, len(df)))
            calls = df.drop(columns="churned", errors="ignore").nlargest(int(top), "risk")
            st.dataframe(calls, hide_index=True)
            st.download_button("Download the call list", calls.to_csv(index=False), "call_list.csv")

with about:
    st.write(f"A small neural network, tested on {info['test_customers']} customers it had not seen. "
             f"AUC: {info['auc']} (0.5 is guessing, 1.0 is perfect).")
    st.write("The data is made up for teaching. Do not use these results for real customers.")
