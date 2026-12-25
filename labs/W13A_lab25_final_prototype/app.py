"""Final app: one menu, three pages. Replace the example content with your team's."""
import streamlit as st

st.set_page_config(page_title="Retail decision helper", layout="wide")
st.navigation([st.Page("pages_app/home.py", title="Home", default=True),
               st.Page("pages_app/predict_page.py", title="Predict"),
               st.Page("pages_app/ask_page.py", title="Ask the documents")]).run()
