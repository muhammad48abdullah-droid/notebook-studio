import sys
from pathlib import Path
import streamlit as st
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.gemini_assistant import NotebookAssistant
from src.source_store import SourceStore

load_dotenv()

st.set_page_config(page_title="NotebookLM Mini Studio", page_icon="📓", layout="wide")
st.title("📓 NotebookLM Mini Studio")
st.caption("Add notes or sources in the form, ask source-grounded questions with citations, and generate summaries or quizzes.")

if "store" not in st.session_state:
    store = SourceStore()
    store.add_source(
        "DBMS Core Notes",
        "A DBMS centrally manages data, reduces redundancy, improves consistency, and enforces access control. "
        "ER diagrams model entities (rectangles), attributes (ovals), and relationships (diamonds) with cardinalities like 1:1, 1:N, and M:N.",
    )
    st.session_state.store = store

if "qa_history" not in st.session_state:
    st.session_state.qa_history = []

store: SourceStore = st.session_state.store

with st.sidebar:
    st.header("📥 Add Source")
    with st.form("add_source_form", clear_on_submit=True):
        src_title = st.text_input("Source Title", placeholder="e.g., DBMS Lecture 03")
        src_content = st.text_area(
            "Paste Notes or Text",
            height=160,
            placeholder="Write or paste your lecture notes or study material here...",
        )
        submitted = st.form_submit_button("➕ Add Source", use_container_width=True)
        if submitted:
            try:
                added = store.add_source(src_title, src_content)
                st.success(f"Added: [{added.source_id}] {added.title}")
            except ValueError as e:
                st.error(str(e))

    st.divider()
    st.subheader(f"📚 Current Sources ({len(store.sources)})")
    if store.sources:
        for s in store.sources:
            with st.expander(f"[{s.source_id}] {s.title}"):
                st.write(s.content)
        if st.button("🗑️ Clear All Sources", use_container_width=True):
            store.clear()
            st.session_state.qa_history.clear()
            st.rerun()
    else:
        st.info("No sources added yet. Use the form above to add a source.")

if not store.sources:
    st.warning("Please add at least one source from the sidebar form to get started.")
    st.stop()

context = store.build_context()

tab1, tab2, tab3 = st.tabs([
    "💬 1. Source Q&A + Citations",
    "📝 2. Study Summary",
    "❓ 3. Practice Quiz",
])

with tab1:
    with st.form("ask_question_form"):
        user_q = st.text_input(
            "Ask a question about your sources:",
            placeholder="e.g., What are ER diagrams and cardinalities?",
        )
        ask_btn = st.form_submit_button("🔍 Get Answer", type="primary")

    if ask_btn:
        if not user_q.strip():
            st.warning("Please enter a question first.")
        else:
            try:
                assistant = NotebookAssistant()
                with st.spinner("Generating answer from sources..."):
                    answer = assistant.ask_question(context, user_q.strip())
                citations = store.find_citations(user_q.strip())
                st.session_state.qa_history.append(
                    {"question": user_q.strip(), "answer": answer, "citations": citations}
                )
            except Exception as e:
                st.error(f"Error: {e}")

    for item in reversed(st.session_state.qa_history):
        st.markdown(f"**Question:** {item['question']}")
        st.markdown(item["answer"])
        if item["citations"]:
            st.markdown("**📌 Matched Citations:**")
            for c in item["citations"]:
                st.caption(f"[{c['source_id']}] **{c['title']}** — {c['excerpt']}")
        st.divider()

with tab2:
    if st.button("✨ Generate Summary", type="primary"):
        try:
            assistant = NotebookAssistant()
            with st.spinner("Generating summary..."):
                summary = assistant.generate_summary(context)
            st.markdown(summary)
        except Exception as e:
            st.error(f"Error: {e}")

with tab3:
    num_q = st.slider("Number of questions", min_value=3, max_value=10, value=5)
    if st.button("🎯 Generate Quiz", type="primary"):
        try:
            assistant = NotebookAssistant()
            with st.spinner("Generating quiz..."):
                quiz = assistant.generate_quiz(context, num_questions=num_q)
            st.markdown(quiz)
        except Exception as e:
            st.error(f"Error: {e}")
