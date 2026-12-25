# Lab 6: Your first Streamlit app
**Goal:** build a page in Python and put it online.

## First half: guided (50 min)
1. Open a terminal in this folder and run `streamlit run app.py`.
2. Change the title. Save the file and choose **Rerun** in the browser.
3. Match each command to what you see: `st.title`, `st.header`, `st.write`, `st.markdown`, `st.caption`.
4. In `st.markdown`, try `**bold**`, a bullet list and a link.

## Second half: your project (50 min)
1. Rewrite the page for **your** manager, decision and data.
2. Upload `app.py` and `requirements.txt` to your GitHub repository.
3. Go to share.streamlit.io, sign in with GitHub, choose **Create app**, and pick your repository and `app.py`.
4. Open the link on your phone.

## Show your teacher
- [ ] Your page running locally
- [ ] Your public link

## If something goes wrong
- **"streamlit is not recognized":** activate the virtual environment from Lab 1, or run `python -m streamlit run app.py`.
- **The online app shows ModuleNotFoundError:** add the missing library to `requirements.txt`.
