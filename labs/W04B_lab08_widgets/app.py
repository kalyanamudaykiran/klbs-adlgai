import numpy as np
import pandas as pd
import streamlit as st
from sklearn.linear_model import LogisticRegression

st.title("Will this customer leave?")

FEATURES = ["tenure_months", "monthly_charge", "support_calls", "yearly_contract"]
data = pd.read_csv("churn.csv")
means, stds = data[FEATURES].mean(), data[FEATURES].std()
model = LogisticRegression().fit(((data[FEATURES] - means) / stds).values, data["churned"])

name = st.text_input("Customer name", "Asha Traders")
tenure = st.slider("Months with us", 1, 72, 6)
charge = st.slider("Monthly charge (Rs)", 250, 1800, 900, step=50)
calls = st.slider("Support calls in the last 3 months", 0, 9, 2)
contract = st.selectbox("Contract", ["Monthly", "Yearly"])

customer = np.array([tenure, charge, calls, int(contract == "Yearly")])
risk = model.predict_proba([(customer - means.values) / stds.values])[0, 1]

st.metric(f"Chance that {name} leaves", f"{risk:.0%}")
if risk > 0.35:
    st.warning("Suggested action: call this week.")
else:
    st.success("Suggested action: no call needed now.")
