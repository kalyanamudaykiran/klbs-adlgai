import streamlit as st

st.title("Customer churn helper")
st.header("Who is this for?")
st.write("A retention manager who has time to call only 50 customers a week.")

st.header("What will it do?")
st.markdown("""
1. Read a list of customers
2. Predict who may leave
3. Suggest **who to call first**
""")

name = "your name here"
st.caption(f"Built by {name} for Applied Deep Learning and Generative AI")
