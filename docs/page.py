from pathlib import Path

import streamlit as st

DOCS_DIR = Path("docs")


def list_docs():
    return sorted(
        DOCS_DIR.rglob("*.md"), key=lambda p: p.relative_to(DOCS_DIR).as_posix()
    )


st.title("Documentação")

docs = list_docs()
selected = st.selectbox(
    "Arquivo",
    options=docs,
    format_func=lambda p: p.relative_to(DOCS_DIR).as_posix(),
)

st.markdown(selected.read_text(encoding="utf-8"))
