"""The trained network, written out as the arithmetic from Lectures 3 to 5."""
import numpy as np


def predict(X):
    m = np.load("model.npz")
    h = (np.asarray(X, dtype="float32") - m["mean"]) / m["std"]
    h = np.maximum(0, h @ m["w0"] + m["w1"])         # hidden layer 1 with ReLU
    h = np.maximum(0, h @ m["w2"] + m["w3"])         # hidden layer 2 with ReLU
    return (1 / (1 + np.exp(-(h @ m["w4"] + m["w5"])))).ravel()    # sigmoid
