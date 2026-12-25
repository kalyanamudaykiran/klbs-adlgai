import time
import pandas as pd
import requests
import streamlit as st
from llm import API_MODEL, LOCAL_MODEL, api_key, chat, ollama_running

st.title("Local or online model?")
MODELS = {}
if ollama_running():
    MODELS[f"Local: {LOCAL_MODEL}"] = "ollama"
if api_key():
    MODELS[f"Online: {API_MODEL}"] = "api"
if not MODELS:
    st.error("Start Ollama or add MISTRAL_API_KEY first.")
    st.stop()
if len(MODELS) == 1:
    st.info("Only one model is available, so there is nothing to compare it with yet.")

st.session_state.setdefault("scores", [])
prompt = st.text_area("Prompt for every model", "Write a polite 60-word reply to a customer whose parcel is 3 days late.")

if st.button("Run"):
    st.session_state.runs = []
    for name, backend in MODELS.items():
        start = time.perf_counter()
        try:
            text = chat([{"role": "user", "content": prompt}], backend)
        except requests.RequestException as problem:
            text = f"Failed: {problem}"
        st.session_state.runs.append((name, text, time.perf_counter() - start))

for name, text, seconds in st.session_state.get("runs", []):
    st.subheader(name)
    st.caption(f"{seconds:.1f} seconds, {len(text.split())} words")
    st.write(text)
    st.slider("Your score", 1, 5, 3, key="score " + name)

if st.session_state.get("runs") and st.button("Save scores"):
    for name, text, seconds in st.session_state.runs:
        st.session_state.scores.append({"model": name, "seconds": round(seconds, 1), "score": st.session_state["score " + name]})

if st.session_state.scores:
    st.subheader("Results so far")
    table = pd.DataFrame(st.session_state.scores)
    st.dataframe(table.groupby("model").agg(prompts=("score", "size"), average_score=("score", "mean"), average_seconds=("seconds", "mean")).round(1))
