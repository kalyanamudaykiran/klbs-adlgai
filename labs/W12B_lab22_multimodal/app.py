import numpy as np
import requests
import streamlit as st
from PIL import Image, ImageOps
from llm import chat

NAMES = ["T-shirt", "Trouser", "Pullover", "Dress", "Coat", "Sandal", "Shirt", "Sneaker", "Bag", "Ankle boot"]
st.title("Photo to product listing")


@st.cache_resource
def load_cnn():
    import keras
    return keras.models.load_model("product_cnn.keras")


def prepare(photo):
    """Make a photo look like the training images: grey, 28 x 28, bright item on black."""
    img = np.asarray(ImageOps.pad(photo.convert("L"), (28, 28), color=255), dtype="float32") / 255
    if np.median([img[0], img[-1]]) > 0.5:               # light background
        img = 1 - img
    return img[None, ..., None]


file = st.file_uploader("Product photo on a plain background", type=["png", "jpg", "jpeg"])
if not file:
    st.stop()
photo = Image.open(file)
st.image(photo, width=220)
try:
    chances = load_cnn().predict(prepare(photo), verbose=0)[0]
except (OSError, ValueError):
    st.error("Put product_cnn.keras from Lab 11 in this folder first.")
    st.stop()

best = int(chances.argmax())
st.write(f"The model sees: **{NAMES[best]}** ({chances[best]:.0%})")
if chances[best] < 0.7:
    st.warning("Low confidence. A person should check this one.")
item = st.selectbox("Confirm the product", NAMES, index=best)
details = st.text_input("Facts to include", "cotton, blue, sizes S to XL")

if st.button("Write the listing"):
    try:
        st.write(chat([{"role": "user", "content": f"Write a 50-word online listing for a {item}. Use only these facts and add nothing else: {details}."}]))
    except (RuntimeError, requests.RequestException) as problem:
        st.error(f"The model did not answer. {problem}")
