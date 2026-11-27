

import os
from dotenv import load_dotenv
load_dotenv()
import streamlit as st
from pypdf import PdfReader
from langchain_groq import ChatGroq

st.set_page_config(page_title="Fast PDF QA", layout="centered")
st.title("⚡ Pure Groq PDF QA")


llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0)

if "pdf_messages" not in st.session_state:
    st.session_state.pdf_messages = []

uploaded_file = st.file_uploader("Upload PDF:", type=["pdf"])

@st.cache_data
def load_pdf(file):
    return "".join([p.extract_text() or "" for p in PdfReader(file).pages])

if uploaded_file:
    raw_text = load_pdf(uploaded_file)
    if not raw_text.strip():
        st.error("Empty or scanned PDF.")
        st.stop()

    for msg in st.session_state.pdf_messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if query := st.chat_input("Ask a question about this document:"):
        st.session_state.pdf_messages.append({"role": "user", "content": query})
        with st.chat_message("user"):
            st.markdown(query)
            
        with st.chat_message("ai"):
            try:
                # Kept at 15000 characters (~3750 tokens) to ensure maximum speed and safety
                prompt = f"Context:\n{raw_text[:15000]}\n\nQuestion: {query}"
                res = llm.invoke(prompt).content
                st.markdown(res)
                st.session_state.pdf_messages.append({"role": "ai", "content": res})
            except Exception as e:
                st.error(f"Error: {e}")


























































































































































