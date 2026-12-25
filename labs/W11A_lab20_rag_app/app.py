import requests
import streamlit as st
from rag import NOT_FOUND, answer, build_index, chunk, read_pdf

st.set_page_config(page_title="Policy assistant")
st.title("Ask the policy documents")

files = st.file_uploader("Upload PDF documents", type="pdf", accept_multiple_files=True)
if not files:
    st.info("Upload the PDFs from the policies folder to try it.")
    st.stop()


@st.cache_resource(max_entries=5, show_spinner="Reading the documents...")
def prepare(documents):
    """Cached on the file names and contents, so it runs once for each set of files."""
    import io
    pages = [p for name, data in documents for p in read_pdf(io.BytesIO(data), name)]
    pieces = [p for p in chunk(pages) if p["text"].strip()]
    return (build_index(pieces), pieces) if pieces else (None, [])


try:
    index, pieces = prepare(tuple((f.name, f.getvalue()) for f in files))
except (RuntimeError, requests.RequestException) as problem:
    st.error(f"The model is not available. {problem}")
    st.stop()
if not pieces:
    st.error("No text was found. These may be scanned pages, which need text recognition first.")
    st.stop()

question = st.text_input("Your question", placeholder="How many days can I work from home?")
if question.strip():
    try:
        with st.spinner("Searching..."):
            text, found = answer(question, index, pieces)
    except (RuntimeError, requests.RequestException) as problem:
        st.error(f"The model did not answer. {problem}")
        st.stop()
    st.write(text)
    if NOT_FOUND.lower() not in text.lower():
        st.subheader("Sources")
        for n, f in enumerate(found, 1):
            if f"[{n}]" in text:
                with st.expander(f"[{n}] {f['source']}, page {f['page']}"):
                    st.write(f["text"])
    st.caption("Check the source before you act on an answer.")
