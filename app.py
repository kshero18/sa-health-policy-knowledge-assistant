from pathlib import Path
import sys

import streamlit as st


BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR / "src"))

from rag import respond


st.set_page_config(page_title="SA Health Policy Knowledge Assistant", layout="wide")


@st.cache_resource
def get_llm():
    from llm import load_llm
    return load_llm()


def retrieve_sources(question, top_k):
    from retrieve import retrieve
    return retrieve(question, top_k)


def generate(system, user):
    from llm import generate_answer
    return generate_answer(get_llm(), system, user)


st.title("SA Health Policy Knowledge Assistant")
st.write("Search locally indexed SA Health privacy and governance documents.")
st.caption("Independent portfolio project for policy lookup. Use public documents and keep personal information out of questions.")

with st.form("policy_search"):
    question = st.text_area("Policy question", value="When is a Privacy Impact Assessment required?")
    passages, mode = st.columns(2)
    top_k = passages.slider("Passages to retrieve", min_value=1, max_value=5, value=3)
    excerpts_only = mode.checkbox("Excerpts only")
    submitted = st.form_submit_button("Search policy documents", type="primary")

if submitted:
    with st.spinner("Checking policy evidence…"):
        try:
            result = respond(question, retrieve_sources, None if excerpts_only else generate, top_k=top_k)
        except FileNotFoundError as error:
            st.error(str(error))
            st.info("Build the document index first. For a missing GGUF model, try Excerpts only.")
            st.stop()
        except (ImportError, OSError, RuntimeError, ValueError):
            st.error("Search could not run. Check the local dependencies, document index and model setup in the README.")
            st.stop()

    st.subheader("Response")
    if result.status in {"empty", "clinical", "insufficient_evidence", "unverified_citations"}:
        st.warning(result.text)
    else:
        st.write(result.text)

    if result.sources:
        st.subheader("Source excerpts")
        for i, chunk in enumerate(result.sources, 1):
            label = f"S{i} · {chunk['source']} · PDF page {chunk['page']}"
            if i in result.cited:
                label += " · cited"
            with st.expander(label, expanded=i in result.cited or excerpts_only):
                st.caption(f"Cosine similarity {chunk['score']:.3f}")
                st.text(chunk["text"][:900])
