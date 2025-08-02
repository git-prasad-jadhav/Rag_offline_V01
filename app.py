import streamlit as st
from pdf_loader import extract_text_from_pdf
from chunk_text import split_text
from embed_store import embed_chunks, save_faiss_index, load_faiss_index
from retrieve_answer import retrieve_chunks
from llm_runner import generate_answer
import numpy as np
import os

st.set_page_config(page_title="Offline PDF QA RAG", layout="wide")
st.title("📄 Offline PDF QA (RAG with Mistral-7B)")

if "chunks" not in st.session_state:
    st.session_state.chunks = []
if "index_loaded" not in st.session_state:
    st.session_state.index_loaded = False

uploaded_file = st.file_uploader("Upload a PDF", type="pdf")
if uploaded_file:
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())
    text = extract_text_from_pdf("temp.pdf")
    chunks = split_text(text)
    st.session_state.chunks = chunks
    embeddings = embed_chunks(chunks)
    save_faiss_index(np.array(embeddings))
    st.session_state.index_loaded = True
    st.success("PDF processed and indexed!")

if st.session_state.index_loaded:
    question = st.text_input("Ask a question based on the PDF:")
    if st.button("Get Answer") and question:
        index = load_faiss_index()
        top_chunks = retrieve_chunks(question, st.session_state.chunks, index)
        context = "\n".join(top_chunks)
        answer = generate_answer(context, question)
        st.markdown("### 🧠 Answer:")
        st.write(answer)
