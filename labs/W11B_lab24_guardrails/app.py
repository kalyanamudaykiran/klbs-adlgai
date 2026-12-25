import streamlit as st
from guardrails import check_answer, check_question, safe_call
from llm import chat

st.title("Guardrails tester")
PASSAGE = "The hotel limit is Rs 4,500 a night in metro cities and Rs 3,000 a night in other cities."
st.write("**The only source:**", PASSAGE)

question = st.text_input("Question", "What is the hotel limit in Hyderabad?")
problems = check_question(question)
if problems:
    for p in problems:
        st.error(p)
    st.stop()

if st.button("Ask"):
    messages = [{"role": "system", "content": "Answer only from the passage and end with [1]. If it is not there, say you could not find it."},
                {"role": "user", "content": f"Passages:\n[1] (travel) {PASSAGE}\n\nQuestion: {question}"}]
    text, worked = safe_call(lambda: chat(messages, temperature=0),
                             "The assistant is not available. Please contact the travel desk.")
    st.write(text)
    if worked:
        for w in check_answer(text, [PASSAGE]):
            st.warning(w)
