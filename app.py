from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Lab de ML", layout="centered")


def load_meta(folder: Path) -> dict:
    namespace = {}
    exec((folder / "meta.py").read_text(encoding="utf-8"), namespace)
    return namespace


def discover_projects():
    pages = []
    for folder in sorted(Path("projects").iterdir()):
        if not folder.is_dir() or not (folder / "page.py").exists():
            continue
        meta = load_meta(folder)
        pages.append(
            st.Page(
                str(folder / "page.py"),
                title=meta["TITLE"],
                icon=meta.get("ICON"),
                url_path=folder.name,
            )
        )
    return pages


pages = {
    "Projetos": discover_projects(),
    "Documentação": [
        st.Page("docs/page.py", title="Documentação", icon="📄", url_path="docs"),
    ],
}

pg = st.navigation(pages)
pg.run()
