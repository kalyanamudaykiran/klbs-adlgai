import pandas as pd
import streamlit as st

st.title("Customer list checker")
NEEDED = ["customer_id", "tenure_months", "monthly_charge", "support_calls"]

if "history" not in st.session_state:       # created once, then kept between reruns
    st.session_state.history = []

file = st.file_uploader("Upload a customer list", type="csv")
if file is None:
    st.info("Upload churn.csv to try it.")
    st.stop()

try:
    df = pd.read_csv(file)
except (UnicodeDecodeError, pd.errors.ParserError, pd.errors.EmptyDataError):
    st.error("This file could not be read. Save it as CSV (UTF-8) and try again.")
    st.stop()

missing = [c for c in NEEDED if c not in df.columns]
if missing:
    st.error("Missing columns: " + ", ".join(missing))
    st.stop()

st.success(f"{len(df):,} customers loaded")
limit = st.slider("Flag customers with at least this many support calls", 1, 9, 4)
flagged = df[df["support_calls"] >= limit]
st.dataframe(flagged, hide_index=True)
st.download_button("Download the call list", flagged.to_csv(index=False), "call_list.csv")

if st.button("Save this result"):
    st.session_state.history.append({"file": file.name, "limit": limit, "flagged": len(flagged)})
if st.session_state.history:
    st.subheader("Saved results")
    st.table(pd.DataFrame(st.session_state.history))
