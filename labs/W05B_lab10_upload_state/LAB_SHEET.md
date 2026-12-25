# Lab 10: File upload and memory
**Goal:** accept a user's file safely, and remember things between clicks.

## First half: guided (50 min)
1. Run `streamlit run app.py` and upload `churn.csv`.
2. Upload `daily_sales.csv` instead. Read the message a user would see.
3. Save two results. Then replace `st.session_state.history` with an ordinary list and see what is lost.

## Your turn
1. Add a **Clear saved results** button.
2. Accept an image as well: `st.file_uploader("Product photo", type=["png", "jpg"])`, then show it with `st.image`.

## Second half: your project (50 min)
Add CSV upload to your app. Check the columns, and give a helpful message for each mistake a user could make.

## Show your teacher (Checkpoint 2)
- [ ] Clean data
- [ ] A baseline and a first neural network, with their scores
- [ ] Your upload screen handling a wrong file
