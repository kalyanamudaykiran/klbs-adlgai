import requests
import streamlit as st
from llm import chat, pick_backend

st.title("Retail assistant")
ROLES = {"Analyst": "You are a careful retail analyst. Keep answers under 100 words. If you do not know, say so.",
         "Trainer": "You train new store staff. Use simple words and one example in each answer."}

with st.sidebar:
    role = st.selectbox("Assistant role", list(ROLES))
    creativity = st.slider("Creativity", 0.0, 1.0, 0.2)
    if st.button("New chat"):
        st.session_state.messages = []

st.session_state.setdefault("messages", [])
for m in st.session_state.messages:
    st.chat_message(m["role"]).write(m["content"])

question = st.chat_input("Ask about retail")
if question:
    st.chat_message("user").write(question)
    st.session_state.messages.append({"role": "user", "content": question})
    history = st.session_state.messages[-10:]           # keep only the latest messages
    try:
        with st.spinner("Thinking..."):
            reply = chat([{"role": "system", "content": ROLES[role]}] + history, pick_backend(), creativity)
        st.chat_message("assistant").write(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})
    except (RuntimeError, requests.RequestException) as problem:
        st.session_state.messages.pop()
        st.error(f"The model did not answer. {problem}")
