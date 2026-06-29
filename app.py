from pathlib import Path
import sys

import streamlit as st


BASE_DIR = Path(__file__).resolve().parent
SRC_DIR = BASE_DIR / "src"

# Allow app.py to import files from src/
sys.path.append(str(SRC_DIR))

from retrieve import retrieve
from llm import load_llm, generate_answer
from safety import classify_question
from rag import build_context, build_prompts


st.set_page_config(
    page_title="SA Health Governance RAG Assistant",
    page_icon="🏥",
    layout="wide",
)


@st.cache_resource
def get_llm():
    return load_llm()


st.title("🏥 Offline SA Health Governance RAG Assistant")

st.write(
    "Ask questions about the SA Health policy documents loaded into your local RAG system. "
    "This tool answers from local documents only."
)

question = st.text_area(
    "Enter your question",
    value="When is a Privacy Impact Assessment required?",
    height=100,
)

top_k = st.slider(
    "Number of document chunks to retrieve",
    min_value=1,
    max_value=5,
    value=3,
)

ask_button = st.button("Ask")

if ask_button:
    if not question.strip():
        st.warning("Please enter a question.")
        st.stop()

    safety_result = classify_question(question)

    st.subheader("Safety check")
    st.write(f"**Category:** {safety_result['category']}")

    if not safety_result["is_safe"]:
        st.error(safety_result["message"])
        st.write(f"Matched terms: {', '.join(safety_result['matched_terms'])}")
        st.stop()

    with st.spinner("Retrieving relevant document chunks..."):
        retrieved_chunks = retrieve(question, top_k=top_k)

    if not retrieved_chunks:
        st.warning("No relevant document chunks were found.")
        st.stop()

    st.subheader("Retrieved sources")

    for i, chunk in enumerate(retrieved_chunks, start=1):
        with st.expander(
            f"Source {i}: {chunk['source']} | page {chunk['page']} | score {chunk['score']:.4f}"
        ):
            st.write(chunk["text"])

    context = build_context(retrieved_chunks)
    system_prompt, user_prompt = build_prompts(question, context)

    with st.spinner("Generating answer using local LLM..."):
        llm = get_llm()
        answer = generate_answer(llm, system_prompt, user_prompt)

    st.subheader("Answer")
    st.write(answer)