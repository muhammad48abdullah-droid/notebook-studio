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

# Orange Book Editorial Design
st.markdown(
    """
    <style>
        .stApp {
            background: linear-gradient(180deg, #fffaf5 0%, #fff7ed 48%, #ffedd5 100%);
            color: #1c1917;
            font-family: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        }

        header[data-testid="stHeader"] {
            background: rgba(255, 250, 245, 0.85) !important;
            border-bottom: 1px solid #fed7aa !important;
        }

        .block-container {
            padding-top: 2rem !important;
            padding-bottom: 3rem !important;
        }

        .orange-hero {
            background: #ffffff;
            border: 1px solid #fed7aa;
            border-left: 6px solid #ea580c;
            border-radius: 18px;
            padding: 1.7rem 2rem;
            margin-bottom: 1.25rem;
            box-shadow: 0 12px 30px rgba(234, 88, 12, 0.08);
        }

        .orange-tag {
            display: inline-block;
            background: #ffedd5;
            color: #c2410c;
            border: 1px solid #fdba74;
            font-size: 0.76rem;
            font-weight: 700;
            letter-spacing: 0.04em;
            text-transform: uppercase;
            padding: 0.25rem 0.7rem;
            border-radius: 999px;
            margin-bottom: 0.65rem;
        }

        .orange-hero h1 {
            color: #1c1917 !important;
            font-size: 2rem !important;
            font-weight: 800 !important;
            margin: 0 0 0.35rem 0 !important;
        }

        .orange-hero p {
            color: #57534e !important;
            font-size: 1rem !important;
            margin: 0 !important;
        }

        .orange-stat {
            background: #ffffff;
            border: 1px solid #fed7aa;
            border-radius: 16px;
            padding: 0.95rem 1rem;
            text-align: center;
            box-shadow: 0 6px 18px rgba(234, 88, 12, 0.05);
        }

        .orange-stat .num {
            font-size: 1.4rem;
            font-weight: 800;
            color: #ea580c;
        }

        .orange-stat .lbl {
            font-size: 0.82rem;
            font-weight: 600;
            color: #78716c;
            margin-top: 0.15rem;
        }

        .orange-card {
            background: #ffffff;
            border: 1px solid #fed7aa;
            border-left: 4px solid #ea580c;
            border-radius: 16px;
            padding: 1.2rem 1.4rem;
            margin-bottom: 1rem;
            box-shadow: 0 8px 22px rgba(28, 25, 23, 0.05);
        }

        .orange-q {
            font-weight: 700;
            color: #1c1917;
            font-size: 1.03rem;
            margin-bottom: 0.55rem;
        }

        .orange-cite {
            background: #fff7ed;
            border: 1px solid #fed7aa;
            border-radius: 12px;
            padding: 0.75rem 0.95rem;
            margin-top: 0.75rem;
            font-size: 0.87rem;
            color: #44403c;
        }

        div[data-testid="stSidebar"] {
            background: #fffaf5 !important;
            border-right: 1px solid #fed7aa !important;
        }

        div[data-testid="stForm"] {
            background: #ffffff;
            border: 1px solid #fed7aa;
            border-radius: 16px;
            padding: 1rem 1.15rem;
            box-shadow: 0 6px 18px rgba(234, 88, 12, 0.05);
        }

        .stTextInput input, .stTextArea textarea {
            background: #fffaf5 !important;
            color: #1c1917 !important;
            border: 1px solid #fdba74 !important;
            border-radius: 11px !important;
        }

        .stButton > button[kind="primary"], .stFormSubmitButton > button {
            background: #ea580c !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 11px !important;
            font-weight: 600 !important;
        }

        .stButton > button[kind="primary"]:hover, .stFormSubmitButton > button:hover {
            background: #c2410c !important;
        }

        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
            background: #ffedd5;
            padding: 6px;
            border-radius: 14px;
            border: 1px solid #fed7aa;
            margin-bottom: 1rem;
        }

        .stTabs [data-baseweb="tab"] {
            border-radius: 10px;
            color: #44403c;
            font-weight: 600;
        }

        .stTabs [aria-selected="true"] {
            background: #ea580c !important;
            color: #ffffff !important;
        }

        div[data-testid="stExpander"] {
            background: #ffffff;
            border: 1px solid #fed7aa;
            border-radius: 12px !important;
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

st.markdown(
    """
    <div class="orange-hero">
        <span class="orange-tag">Orange Book Editorial Edition</span>
        <h1>📓 NotebookLM Mini Studio</h1>
        <p>Ask source-grounded questions with citations, generate crisp study summaries, and practice with custom quizzes.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

total_words = sum(len(s.content.split()) for s in store.sources)
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown(
        f'<div class="orange-stat"><div class="num">{len(store.sources)}</div><div class="lbl">Active Sources</div></div>',
        unsafe_allow_html=True,
    )
with c2:
    st.markdown(
        f'<div class="orange-stat"><div class="num">{total_words}</div><div class="lbl">Study Words</div></div>',
        unsafe_allow_html=True,
    )
with c3:
    st.markdown(
        f'<div class="orange-stat"><div class="num">{len(st.session_state.qa_history)}</div><div class="lbl">Questions Answered</div></div>',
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
                <div class="orange-card">
                    <div class="orange-q">❓ {item['question']}</div>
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
                    f'<div class="orange-cite">📌 <b>Matched Citations</b><br>{cite_lines}</div>',
                    unsafe_allow_html=True,
                )
            st.markdown("</div>", unsafe_allow_html=True)
