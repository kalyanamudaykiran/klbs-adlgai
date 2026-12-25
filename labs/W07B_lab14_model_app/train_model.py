"""Train the churn network and save it as one small file.

The app then needs only NumPy, not TensorFlow, so it starts quickly online.
"""
import json
import keras
import numpy as np
import pandas as pd
from keras import layers
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split

FEATURES = ["tenure_months", "monthly_charge", "support_calls", "late_payments", "yearly_contract", "uses_app"]
keras.utils.set_random_seed(7)
df = pd.read_csv("churn.csv")
X_train, X_test, y_train, y_test = train_test_split(
    df[FEATURES].values.astype("float32"), df["churned"].values, test_size=0.25, random_state=7, stratify=df["churned"])
mean, std = X_train.mean(0), X_train.std(0)

net = keras.Sequential([layers.Input((len(FEATURES),)), layers.Dense(32, activation="relu"),
                        layers.Dense(16, activation="relu"), layers.Dense(1, activation="sigmoid")])
net.compile(optimizer="adam", loss="binary_crossentropy")
net.fit((X_train - mean) / std, y_train, epochs=25, batch_size=32, verbose=0)

w = net.get_weights()                        # three layers: weights and bias for each
np.savez("model.npz", mean=mean, std=std, **{f"w{i}": x for i, x in enumerate(w)})

from model import predict                    # the version the app uses
theirs = net.predict((X_test - mean) / std, verbose=0).ravel()
ours = predict(X_test)
assert np.allclose(theirs, ours, atol=1e-4), "The two versions disagree"
auc = roc_auc_score(y_test, ours)
json.dump({"auc": round(float(auc), 3), "test_customers": len(y_test), "features": FEATURES}, open("model_info.json", "w"))
print("Saved model.npz. AUC on new customers:", round(auc, 3))
