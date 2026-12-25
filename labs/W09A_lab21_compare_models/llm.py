"""One small helper for talking to a language model.

It uses Ollama on this computer if it is running. If not, it uses Mistral's
online API, which needs a key called MISTRAL_API_KEY. You never need to
change the rest of your app when you move it online.
"""
import os
import requests

OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434")
LOCAL_MODEL = os.environ.get("LOCAL_MODEL", "mistral")          # weak PC: "llama3.2:3b"
LOCAL_EMBED = os.environ.get("LOCAL_EMBED", "nomic-embed-text")
API_URL = "https://api.mistral.ai/v1"
API_MODEL = os.environ.get("API_MODEL", "mistral-small-latest")


def api_key():
    """Look for the key in the environment, then in Streamlit secrets."""
    key = os.environ.get("MISTRAL_API_KEY")
    if key:
        return key
    try:
        import streamlit as st
        return st.secrets["MISTRAL_API_KEY"]
    except Exception:
        return None


def ollama_running():
    try:
        return requests.get(OLLAMA_URL + "/api/tags", timeout=2).ok
    except requests.RequestException:
        return False


def pick_backend():
    if ollama_running():
        return "ollama"
    if api_key():
        return "api"
    raise RuntimeError("No model found. Start Ollama, or set MISTRAL_API_KEY.")


def chat(messages, backend=None, temperature=0.2, model=None):
    """messages is a list like [{"role": "user", "content": "Hello"}]."""
    backend = backend or pick_backend()
    if backend == "ollama":
        r = requests.post(OLLAMA_URL + "/api/chat", timeout=300, json={
            "model": model or LOCAL_MODEL, "messages": messages, "stream": False,
            "options": {"temperature": temperature}})
        r.raise_for_status()
        return r.json()["message"]["content"]
    r = requests.post(API_URL + "/chat/completions", timeout=120,
                      headers={"Authorization": f"Bearer {api_key()}"},
                      json={"model": model or API_MODEL, "messages": messages,
                            "temperature": temperature})
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"]


def embed(texts, backend=None):
    """Turn a list of texts into a list of vectors (lists of numbers)."""
    backend = backend or pick_backend()
    if backend == "ollama":
        r = requests.post(OLLAMA_URL + "/api/embed", timeout=300,
                          json={"model": LOCAL_EMBED, "input": texts})
        r.raise_for_status()
        return r.json()["embeddings"]
    r = requests.post(API_URL + "/embeddings", timeout=120,
                      headers={"Authorization": f"Bearer {api_key()}"},
                      json={"model": "mistral-embed", "input": texts})
    r.raise_for_status()
    return [d["embedding"] for d in r.json()["data"]]
