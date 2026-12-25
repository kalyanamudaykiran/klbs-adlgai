import glob
import os
import streamlit as st
from guardrails import check_answer, check_question, safe_call
from rag import NOT_FOUND, answer, build_index, chunk, read_pdf

st.title("Ask the documents")


@st.cache_resource(show_spinner="Reading the documents...")
def prepare():
    pieces = chunk([p for f in sorted(glob.glob("policies/*.pdf")) for p in read_pdf(f, os.path.basename(f))])
    return build_index(pieces), pieces


ready, ok = safe_call(prepare, None)
if not ok:
    st.error("The assistant is not available now. Please contact the HR desk.")
    st.stop()
index, pieces = ready

question = st.text_input("Your question", placeholder="What is the hotel limit in metro cities?")
if question:
    for problem in check_question(question):
        st.error(problem)
    if check_question(question):
        st.stop()
    result, ok = safe_call(lambda: answer(question, index, pieces), None)
    if not ok:
        st.error("The assistant did not answer. Please try again.")
        st.stop()
    text, found = result
    st.write(text)
    if NOT_FOUND.lower() not in text.lower():
        for w in check_answer(text, [f["text"] for f in found]):
            st.warning(w)
        for n, f in enumerate(found, 1):
            if f"[{n}]" in text:
                with st.expander(f"[{n}] {f['source']}, page {f['page']}"):
                    st.write(f["text"])
