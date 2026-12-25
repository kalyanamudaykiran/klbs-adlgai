import time
import numpy as np
import pandas as pd
import streamlit as st

st.title("Make it faster with caching")


def slow_load():
    time.sleep(2)                        # stands for a big file or a slow database
    return pd.read_csv("churn.csv")


@st.cache_data(ttl=600)                  # keeps the RESULT for 10 minutes
def quick_load():
    return slow_load()


@st.cache_resource                       # keeps the OBJECT itself, shared by all users
def load_model():
    time.sleep(2)                        # stands for loading a large model
    return {"weights": np.random.default_rng(0).normal(size=5)}


use_cache = st.toggle("Use caching")
st.slider("Move me to rerun the app", 0, 10)

start = time.perf_counter()
df = quick_load() if use_cache else slow_load()
model = load_model() if use_cache else {"weights": np.zeros(5)}
st.metric("Loading time", f"{time.perf_counter() - start:.2f} s")
st.write(f"{len(df):,} customers ready")

if st.button("Clear the cache"):
    st.cache_data.clear()
    st.cache_resource.clear()
