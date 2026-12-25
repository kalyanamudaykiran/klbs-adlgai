# Lab 8: Input widgets
**Goal:** let a manager ask "what if?" and see the answer change.

## First half: guided (50 min)
1. Run `streamlit run app.py` and move each slider.
2. Streamlit runs the **whole file again** each time a widget changes. Add `print("running")` at the top and watch the terminal.
3. Find the customer with the highest risk you can create. Does it make business sense?

## Your turn
1. Add a slider for the cut-off (now fixed at 0.35), so the manager can choose it.
2. Add an `st.selectbox` for language, English or Telugu or Hindi, that changes the suggested action.
3. Do not predict when the name is empty. Show `st.info("Enter a name first")` and use `st.stop()`.

## Second half: your project (50 min)
List every input your model needs. Choose a widget for each one, with sensible limits and a default value.

## Show your teacher
- [ ] Your input screen, with limits that stop impossible values
