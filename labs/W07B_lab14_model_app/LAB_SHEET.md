# Lab 14: Put your model behind a screen (Release 1)
**Goal:** a trained network that anyone can use from a link.

## First half: guided (50 min)
1. Run `python train_model.py`. It saves `model.npz` and checks that the small version gives the same answers as Keras.
2. Read `model.py`. Find the weights, bias, ReLU and sigmoid from Lectures 3 to 5.
3. Run `streamlit run app.py` and upload `churn.csv`.

## Your turn
1. Add a bar chart of how many customers fall into low, medium and high risk.
2. Explain the prediction: under **One customer**, show how the risk changes if support calls drop to zero.

## Second half: your project (50 min)
1. Change `FEATURES` and the data file in `train_model.py` to your own.
2. Update the widgets in `app.py`.
3. Upload `app.py`, `model.py`, `model.npz`, `model_info.json` and `requirements.txt` to GitHub, and put the app online.
4. Write your README using `README_TEMPLATE.md`.

Forecasting projects: save your forecast as a CSV and build the app around that file.

## Show your teacher (Release 1)
- [ ] The public link
- [ ] Your baseline and network scores
- [ ] The README

You will show this app to classmates in the gallery walk in Lab 15.

In the Skill In-Sem Exam you will be asked to change this app live, so be sure you understand every line.
