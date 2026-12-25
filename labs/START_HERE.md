# Lab files
Folders are in teaching order: `W03B_lab04` is week 3, second lab, handout skilling session 4.

- **Notebook labs (.ipynb):** upload the notebook to colab.research.google.com. When a cell asks for a file, choose the CSV from the same folder.
- **App labs (app.py):** open a terminal in the folder, then run `pip install -r requirements.txt` and `streamlit run app.py`.
- **Labs with a language model (15 to 18, 20 to 22, 24 and 25):** start Ollama first. Run `ollama pull mistral` and `ollama pull nomic-embed-text` once. On a PC with little memory, run `ollama pull llama3.2:3b` and set `LOCAL_MODEL` to `llama3.2:3b`.
  - Windows: `set LOCAL_MODEL=llama3.2:3b`
  - Mac or Linux: `export LOCAL_MODEL=llama3.2:3b`
- **Going online:** Ollama does not run on Streamlit's free hosting. Add `MISTRAL_API_KEY` in your app's Secrets instead. Never put a key on GitHub.

All customer data, sales data and company policies here are made up for teaching.
