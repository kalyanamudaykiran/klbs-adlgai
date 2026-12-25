import streamlit as st

st.title("Retail decision helper")
st.write("**For:** a store manager who must keep customers and follow company policy.")
a, b = st.columns(2)
a.subheader("Predict")
a.write("Find the customers most likely to leave, and download a call list.")
b.subheader("Ask the documents")
b.write("Get policy answers with the page they come from.")
with st.expander("Limits of this app"):
    st.write("The data and policies are made up for teaching. Predictions can be wrong. A person makes the final decision.")
st.caption("Team: names and roles here")
