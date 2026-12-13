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

st.set_page_config(
    page_title="NotebookLM Mini Studio",
    page_icon="📓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom Styling for a Clean, Modern Studio Look
st.markdown(
    """
    <style>
        .stApp {
            background: linear-gradient(180deg, #f8fafc 0%, #eef2ff 100%);
        }
        .hero-card {
            background: linear-gradient(135deg, #1e1b4b 0%, #312e81 55%, #4338ca 100%);
            color: #ffffff;
            padding: 1.6rem 2rem;
            border-radius: 18px;
            box-shadow: 0 12px 28px rgba(30, 27, 75, 0.16);
            margin-bottom: 1.25rem;
        }
        .hero-card h1 {
            color: #ffffff !important;
            font-size: 2rem !important;
            margin: 0 0 0.35rem 0 !important;
            font-weight: 700 !important;
        }
        .hero-card p {
            color: #e0e7ff !important;
            margin: 0 !important;
            font-size: 1rem !important;
        }
        .metric-pill {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 14px;
            padding: 0.85rem 1rem;
            text-align: center;
            box-shadow: 0 4px 12px rgba(15, 23, 42, 0.04);
        }
        .metric-pill .num {
            font-size: 1.35rem;
            font-weight: 700;
            color: #3730a3;
        }
        .metric-pill .lbl {
            font-size: 0.82rem;
            color: #64748b;
        }
        .qa-card {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-left: 5px solid #4f46e5;
            border-radius: 14px;
            padding: 1.15rem 1.35rem;
            margin-bottom: 1rem;
            box-shadow: 0 6px 18px rgba(15, 23, 42, 0.05);
        }
        .qa-q {
            font-weight: 700;
            color: #0f172a;
            font-size: 1.02rem;
            margin-bottom: 0.5rem;
        }
        .cite-box {
            background: #f1f5f9;
            border-radius: 10px;
            padding: 0.65rem 0.85rem;
            margin-top: 0.65rem;
            font-size: 0.86rem;
            color: #334155;
        }
        div[data-testid="stSidebar"] {
            background-color: #ffffff;
            border-right: 1px solid #e2e8f0;
        }
        .stButton > button[kind="primary"], .stFormSubmitButton > button {
            border-radius: 10px !important;
            font-weight: 600 !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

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

if "summary_text" not in st.session_state:
    st.session_state.summary_text = ""

if "quiz_text" not in st.session_state:
    st.session_state.quiz_text = ""

store: SourceStore = st.session_state.store

# Sidebar: Add Source Form + Source List
with st.sidebar:
    st.markdown("### 📥 Add New Source")
    with st.form("add_source_form", clear_on_submit=True):
        src_title = st.text_input("Source Title", placeholder="e.g., DBMS Lecture 03")
        src_content = st.text_area(
            "Paste Notes or Study Material",
            height=150,
            placeholder="Paste lecture notes, articles, or summaries here...",
        )
        submitted = st.form_submit_button("➕ Add to Notebook", use_container_width=True)
        if submitted:
            try:
                added = store.add_source(src_title, src_content)
                st.success(f"Added [{added.source_id}] {added.title}")
            except ValueError as e:
                st.error(str(e))

    st.divider()
    st.markdown(f"### 📚 Sources ({len(store.sources)})")
    if store.sources:
        for s in store.sources:
            with st.expander(f"[{s.source_id}] {s.title}", expanded=False):
                st.write(s.content)
        if st.button("🗑️ Clear All Sources", use_container_width=True):
            store.clear()
            st.session_state.qa_history.clear()
            st.session_state.summary_text = ""
            st.session_state.quiz_text = ""
            st.rerun()
    else:
        st.info("No sources yet. Add one above to begin.")

# Hero Header
st.markdown(
    """
    <div class="hero-card">
        <h1>📓 NotebookLM Mini Studio</h1>
        <p>Grounded study workspace — ask cited questions, generate crisp summaries, and practice with custom quizzes.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Top Stats Row
total_words = sum(len(s.content.split()) for s in store.sources)
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown(
        f'<div class="metric-pill"><div class="num">{len(store.sources)}</div><div class="lbl">Active Sources</div></div>',
        unsafe_allow_html=True,
    )
with c2:
    st.markdown(
        f'<div class="metric-pill"><div class="num">{total_words}</div><div class="lbl">Study Words</div></div>',
        unsafe_allow_html=True,
    )
with c3:
    st.markdown(
        f'<div class="metric-pill"><div class="num">{len(st.session_state.qa_history)}</div><div class="lbl">Questions Answered</div></div>',
        unsafe_allow_html=True,
    )

st.write("")

if not store.sources:
    st.warning("Please add at least one source from the sidebar form to get started.")
    st.stop()

context = store.build_context()

tab1, tab2, tab3 = st.tabs([
    "💬 Source Q&A & Citations",
    "📝 Study Summary",
    "❓ Practice Quiz",
])

with tab1:
    with st.form("ask_question_form"):
        user_q = st.text_input(
            "Ask a question grounded in your sources",
            placeholder="e.g., What are ER diagrams and cardinalities?",
        )
        ask_btn = st.form_submit_button("✨ Get Grounded Answer", type="primary")

    if ask_btn:
        if not user_q.strip():
            st.warning("Please type a question first.")
        else:
            try:
                assistant = NotebookAssistant(model="gemini-3.5-flash-lite")
                with st.spinner("Searching your sources and crafting an answer..."):
                    answer = assistant.ask_question(context, user_q.strip())
                citations = store.find_citations(user_q.strip())
                st.session_state.qa_history.append(
                    {"question": user_q.strip(), "answer": answer, "citations": citations}
                )
            except Exception as e:
                st.error(f"Error: {e}")

    if not st.session_state.qa_history:
        st.info("Ask a question above to see grounded answers with source citations.")
    else:
        for item in reversed(st.session_state.qa_history):
            st.markdown(
                f"""
                <div class="qa-card">
                    <div class="qa-q">❓ {item['question']}</div>
                """,
                unsafe_allow_html=True,
            )
            st.markdown(item["answer"])
            if item["citations"]:
                cite_lines = "<br>".join(
                    f"<b>[{c['source_id']}] {c['title']}</b>: {c['excerpt']}"
                    for c in item["citations"]
                )
                st.markdown(
                    f'<div class="cite-box">📌 <b>Matched Citations</b><br>{cite_lines}</div>',
                    unsafe_allow_html=True,
                )
            st.markdown("</div>", unsafe_allow_html=True)

with tab2:
    st.markdown("Generate a clean, structured overview strictly from your added sources.")
    if st.button("✨ Generate Study Summary", type="primary"):
        try:
            assistant = NotebookAssistant(model="gemini-3.5-flash-lite")
            with st.spinner("Summarizing your sources..."):
                st.session_state.summary_text = assistant.generate_summary(context)
        except Exception as e:
            st.error(f"Error: {e}")

    if st.session_state.summary_text:
        st.markdown('<div class="qa-card">', unsafe_allow_html=True)
        st.markdown(st.session_state.summary_text)
        st.markdown("</div>", unsafe_allow_html=True)

with tab3:
    st.markdown("Test your understanding with practice questions generated from your notes.")
    num_q = st.slider("Number of questions", min_value=3, max_value=10, value=5)
    if st.button("🎯 Generate Practice Quiz", type="primary"):
        try:
            assistant = NotebookAssistant(model="gemini-3.5-flash-lite")
            with st.spinner("Building your practice quiz..."):
                st.session_state.quiz_text = assistant.generate_quiz(context, num_questions=num_q)
        except Exception as e:
            st.error(f"Error: {e}")

    if st.session_state.quiz_text:
        st.markdown('<div class="qa-card">', unsafe_allow_html=True)
        st.markdown(st.session_state.quiz_text)
        st.markdown("</div>", unsafe_allow_html=True)
