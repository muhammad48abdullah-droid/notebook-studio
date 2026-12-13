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

# Clean Orange Book Editorial Theme
st.markdown(
    """
    <style>
        .stApp {
            background-color: #fff7ed;
            color: #1c1917;
            font-family: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        }

        header[data-testid="stHeader"] {
            background-color: #fff7ed !important;
            border-bottom: 1px solid #fed7aa !important;
        }

        .block-container {
            max-width: 1120px;
            padding-top: 2rem !important;
            padding-bottom: 3rem !important;
        }

        div[data-testid="stSidebar"] {
            background-color: #fffaf5 !important;
            border-right: 1px solid #fed7aa !important;
        }

        .ed-kicker {
            display: inline-block;
            font-size: 0.75rem;
            font-weight: 700;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: #ea580c;
            background: #ffedd5;
            padding: 0.25rem 0.65rem;
            border-radius: 6px;
            margin-bottom: 0.5rem;
        }

        .ed-title {
            font-size: 2.1rem;
            font-weight: 800;
            color: #1c1917;
            line-height: 1.15;
            margin: 0 0 0.4rem 0;
        }

        .ed-subtitle {
            font-size: 1rem;
            color: #57534e;
            margin: 0 0 1.25rem 0;
        }

        .ed-rule {
            border: 0;
            border-top: 1px solid #fed7aa;
            margin: 1rem 0 1.25rem 0;
        }

        .ed-stat {
            background: #ffffff;
            border: 1px solid #fed7aa;
            border-radius: 10px;
            padding: 0.85rem 1rem;
        }

        .ed-stat-val {
            font-size: 1.35rem;
            font-weight: 800;
            color: #ea580c;
        }

        .ed-stat-lbl {
            font-size: 0.8rem;
            color: #78716c;
            font-weight: 600;
        }

        .ed-block {
            background: #ffffff;
            border: 1px solid #fed7aa;
            border-radius: 10px;
            padding: 1.1rem 1.25rem;
            margin-top: 0.85rem;
            margin-bottom: 1rem;
        }

        .ed-q {
            font-size: 1rem;
            font-weight: 700;
            color: #ea580c;
            margin-bottom: 0.45rem;
        }

        .ed-cite {
            background: #fff7ed;
            border-left: 3px solid #ea580c;
            padding: 0.6rem 0.85rem;
            margin-top: 0.7rem;
            font-size: 0.86rem;
            color: #44403c;
            border-radius: 0 6px 6px 0;
        }

        .stTextInput input, .stTextArea textarea {
            background-color: #ffffff !important;
            color: #1c1917 !important;
            border: 1px solid #fdba74 !important;
            border-radius: 8px !important;
        }

        .stButton > button[kind="primary"], .stFormSubmitButton > button {
            background-color: #ea580c !important;
            color: #ffffff !important;
            border: 1px solid #ea580c !important;
            border-radius: 8px !important;
            font-weight: 600 !important;
        }

        .stButton > button[kind="primary"]:hover, .stFormSubmitButton > button:hover {
            background-color: #c2410c !important;
            border-color: #c2410c !important;
        }

        .stTabs [data-baseweb="tab-list"] {
            gap: 1.5rem;
            border-bottom: 1px solid #fed7aa;
            background: transparent;
        }

        .stTabs [data-baseweb="tab"] {
            background: transparent !important;
            color: #57534e !important;
            font-weight: 600;
            padding-bottom: 0.65rem;
        }

        .stTabs [aria-selected="true"] {
            color: #ea580c !important;
            border-bottom: 2px solid #ea580c !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def create_assistant() -> NotebookAssistant:
    return NotebookAssistant(model="gemini-3.5-flash-lite")


def run_summary(assistant: NotebookAssistant, context: str) -> str:
    if hasattr(assistant, "generate_summary"):
        return assistant.generate_summary(context)
    prompt = (
        "Provide a clear, structured study summary using only the provided sources:\n\n"
        f"{context}"
    )
    return assistant.ask_question(context, prompt)


def run_quiz(assistant: NotebookAssistant, context: str, num_questions: int) -> str:
    if hasattr(assistant, "generate_quiz"):
        return assistant.generate_quiz(context, num_questions=num_questions)
    prompt = (
        f"Create {num_questions} practice questions with answers based strictly on these sources:\n\n"
        f"{context}"
    )
    return assistant.ask_question(context, prompt)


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
    st.markdown("### Add Source")
    with st.form("add_source_form", clear_on_submit=True):
        src_title = st.text_input("Title", placeholder="e.g., DBMS Lecture 03")
        src_content = st.text_area(
            "Notes or Text",
            height=150,
            placeholder="Paste lecture notes or study text...",
        )
        submitted = st.form_submit_button("Add Source", use_container_width=True)
        if submitted:
            try:
                added = store.add_source(src_title, src_content)
                st.success(f"Added [{added.source_id}] {added.title}")
            except ValueError as e:
                st.error(str(e))

    st.markdown("---")
    st.markdown(f"### Sources ({len(store.sources)})")
    if store.sources:
        for s in store.sources:
            with st.expander(f"[{s.source_id}] {s.title}", expanded=False):
                st.write(s.content)
        if st.button("Clear All Sources", use_container_width=True):
            store.clear()
            st.session_state.qa_history.clear()
            st.session_state.summary_text = ""
            st.session_state.quiz_text = ""
            st.rerun()
    else:
        st.info("No sources added yet.")

st.markdown('<span class="ed-kicker">Orange Book Edition</span>', unsafe_allow_html=True)
st.markdown('<h1 class="ed-title">NotebookLM Mini Studio</h1>', unsafe_allow_html=True)
st.markdown(
    '<p class="ed-subtitle">Ask source-grounded questions with citations, generate study summaries, and build practice quizzes.</p>',
    unsafe_allow_html=True,
)

total_words = sum(len(s.content.split()) for s in store.sources)
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown(
        f'<div class="ed-stat"><div class="ed-stat-val">{len(store.sources)}</div><div class="ed-stat-lbl">SOURCES</div></div>',
        unsafe_allow_html=True,
    )
with c2:
    st.markdown(
        f'<div class="ed-stat"><div class="ed-stat-val">{total_words}</div><div class="ed-stat-lbl">WORDS</div></div>',
        unsafe_allow_html=True,
    )
with c3:
    st.markdown(
        f'<div class="ed-stat"><div class="ed-stat-val">{len(st.session_state.qa_history)}</div><div class="ed-stat-lbl">Q&A ITEMS</div></div>',
        unsafe_allow_html=True,
    )

st.markdown('<hr class="ed-rule">', unsafe_allow_html=True)

if not store.sources:
    st.warning("Add at least one source from the sidebar to begin.")
    st.stop()

context = store.build_context()

tab1, tab2, tab3 = st.tabs([
    "Source Q&A & Citations",
    "Study Summary",
    "Practice Quiz",
])

with tab1:
    with st.form("ask_question_form"):
        user_q = st.text_input(
            "Ask a question about your sources",
            placeholder="e.g., What are ER diagrams and cardinalities?",
        )
        ask_btn = st.form_submit_button("Get Answer", type="primary")

    if ask_btn:
        if not user_q.strip():
            st.warning("Please enter a question first.")
        else:
            try:
                assistant = create_assistant()
                with st.spinner("Generating answer..."):
                    answer = assistant.ask_question(context, user_q.strip())
                citations = store.find_citations(user_q.strip())
                st.session_state.qa_history.append(
                    {"question": user_q.strip(), "answer": answer, "citations": citations}
                )
            except Exception as e:
                st.error(f"Error: {e}")

    for item in reversed(st.session_state.qa_history):
        st.markdown('<div class="ed-block">', unsafe_allow_html=True)
        st.markdown(f'<div class="ed-q">{item["question"]}</div>', unsafe_allow_html=True)
        st.markdown(item["answer"])
        if item["citations"]:
            cite_html = "<br>".join(
                f"<b>[{c['source_id']}] {c['title']}</b>: {c['excerpt']}"
                for c in item["citations"]
            )
            st.markdown(f'<div class="ed-cite">{cite_html}</div>', unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

with tab2:
    st.write("Click below to generate a study summary from your sources.")
    if st.button("Generate Summary", type="primary", key="btn_gen_summary"):
        try:
            assistant = create_assistant()
            with st.spinner("Generating study summary..."):
                st.session_state.summary_text = run_summary(assistant, context)
        except Exception as e:
            st.error(f"Summary error: {e}")

    if st.session_state.summary_text:
        st.markdown('<div class="ed-block">', unsafe_allow_html=True)
        st.markdown(st.session_state.summary_text)
        st.markdown("</div>", unsafe_allow_html=True)
    else:
        st.info("No summary generated yet. Click **Generate Summary** above.")

with tab3:
    num_q = st.slider("Number of questions", min_value=3, max_value=10, value=5)
    if st.button("Generate Quiz", type="primary", key="btn_gen_quiz"):
        try:
            assistant = create_assistant()
            with st.spinner("Generating practice quiz..."):
                st.session_state.quiz_text = run_quiz(assistant, context, num_questions=num_q)
        except Exception as e:
            st.error(f"Quiz error: {e}")

    if st.session_state.quiz_text:
        st.markdown('<div class="ed-block">', unsafe_allow_html=True)
        st.markdown(st.session_state.quiz_text)
        st.markdown("</div>", unsafe_allow_html=True)
    else:
        st.info("No quiz generated yet. Click **Generate Quiz** above.")
