"""
NotebookLM Mini Studio - Dark Glassmorphism Streamlit Application
----------------------------------------------------------------
A grounded study and research assistant workspace built with Streamlit
and Gemini. Supports adding study sources, asking cited questions,
generating structured summaries, and creating practice quizzes.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

import streamlit as st
from dotenv import load_dotenv

# ==============================================================================
# 1. PROJECT ROOT & MODULE PATH CONFIGURATION
# ==============================================================================
ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.gemini_assistant import NotebookAssistant  # noqa: E402
from src.source_store import SourceStore  # noqa: E402

# Load local environment variables if present (.env)
load_dotenv()

# Default Gemini model used across Q&A, Summary, and Quiz workflows
DEFAULT_GEMINI_MODEL = "gemini-3.5-flash-lite"


# ==============================================================================
# 2. STREAMLIT PAGE CONFIGURATION
# ==============================================================================
st.set_page_config(
    page_title="NotebookLM Mini Studio",
    page_icon="📓",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ==============================================================================
# 3. DARK GLASSMORPHISM STYLESHEET BUILDER
# ==============================================================================
def get_dark_glassmorphism_css() -> str:
    """
    Return the full CSS stylesheet for the Dark Glassmorphism UI.

    Design principles used:
    - Deep midnight/indigo canvas with subtle radial color glows
    - Semi-transparent frosted glass panels using backdrop-filter: blur(...)
    - Crisp light hairline borders (rgba(255, 255, 255, 0.14)) for glass edges
    - High-contrast readable typography on dark surfaces
    """
    return """
    <style>
        /* ------------------------------------------------------------------
           Global App Background & Base Typography
           ------------------------------------------------------------------ */
        .stApp {
            background:
                radial-gradient(circle at 12% 15%, rgba(99, 102, 241, 0.28), transparent 38%),
                radial-gradient(circle at 88% 16%, rgba(168, 85, 247, 0.22), transparent 36%),
                radial-gradient(circle at 76% 84%, rgba(14, 165, 233, 0.20), transparent 40%),
                radial-gradient(circle at 22% 82%, rgba(236, 72, 153, 0.14), transparent 35%),
                linear-gradient(145deg, #060913 0%, #0b1122 50%, #100c24 100%);
            background-attachment: fixed;
            color: #e2e8f0;
            font-family: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        }

        /* Keep Streamlit top header transparent so glass aura flows smoothly */
        header[data-testid="stHeader"] {
            background: rgba(6, 9, 19, 0.35) !important;
            backdrop-filter: blur(12px) !important;
            -webkit-backdrop-filter: blur(12px) !important;
            border-bottom: 1px solid rgba(255, 255, 255, 0.08) !important;
        }

        /* Main container spacing */
        .block-container {
            padding-top: 2.2rem !important;
            padding-bottom: 3rem !important;
        }

        /* ------------------------------------------------------------------
           Glass Hero Banner
           ------------------------------------------------------------------ */
        .glass-hero {
            background: rgba(15, 23, 42, 0.56);
            backdrop-filter: blur(20px) saturate(165%);
            -webkit-backdrop-filter: blur(20px) saturate(165%);
            border: 1px solid rgba(255, 255, 255, 0.15);
            border-radius: 22px;
            padding: 1.75rem 2.1rem;
            margin-bottom: 1.35rem;
            box-shadow:
                0 18px 44px rgba(0, 0, 0, 0.45),
                inset 0 1px 0 rgba(255, 255, 255, 0.14);
        }

        .glass-badge {
            display: inline-block;
            background: rgba(99, 102, 241, 0.22);
            border: 1px solid rgba(165, 180, 252, 0.35);
            color: #c7d2fe;
            font-size: 0.76rem;
            font-weight: 700;
            letter-spacing: 0.06em;
            text-transform: uppercase;
            padding: 0.28rem 0.72rem;
            border-radius: 999px;
            margin-bottom: 0.75rem;
        }

        .glass-hero h1 {
            color: #f8fafc !important;
            font-size: 2.1rem !important;
            font-weight: 800 !important;
            line-height: 1.2 !important;
            margin: 0 0 0.45rem 0 !important;
            letter-spacing: -0.02em;
        }

        .glass-hero p {
            color: #cbd5e1 !important;
            font-size: 1rem !important;
            line-height: 1.55 !important;
            margin: 0 !important;
        }

        /* ------------------------------------------------------------------
           Glass Metric Cards
           ------------------------------------------------------------------ */
        .glass-metric {
            background: rgba(15, 23, 42, 0.52);
            backdrop-filter: blur(16px) saturate(155%);
            -webkit-backdrop-filter: blur(16px) saturate(155%);
            border: 1px solid rgba(255, 255, 255, 0.14);
            border-radius: 18px;
            padding: 1rem 1.15rem;
            text-align: center;
            box-shadow:
                0 10px 28px rgba(0, 0, 0, 0.35),
                inset 0 1px 0 rgba(255, 255, 255, 0.10);
            transition: transform 0.18s ease, border-color 0.18s ease;
        }

        .glass-metric:hover {
            transform: translateY(-2px);
            border-color: rgba(165, 180, 252, 0.35);
        }

        .glass-metric .num {
            font-size: 1.45rem;
            font-weight: 800;
            color: #a5b4fc;
            line-height: 1.25;
        }

        .glass-metric .lbl {
            font-size: 0.82rem;
            font-weight: 600;
            color: #94a3b8;
            margin-top: 0.2rem;
        }

        /* ------------------------------------------------------------------
           Glass Content Cards (Q&A, Summary, Quiz)
           ------------------------------------------------------------------ */
        .glass-card {
            background: rgba(15, 23, 42, 0.58);
            backdrop-filter: blur(18px) saturate(160%);
            -webkit-backdrop-filter: blur(18px) saturate(160%);
            border: 1px solid rgba(255, 255, 255, 0.14);
            border-left: 4px solid #818cf8;
            border-radius: 18px;
            padding: 1.25rem 1.45rem;
            margin-bottom: 1.05rem;
            box-shadow:
                0 14px 32px rgba(0, 0, 0, 0.38),
                inset 0 1px 0 rgba(255, 255, 255, 0.10);
        }

        .glass-card-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 0.75rem;
            margin-bottom: 0.65rem;
            padding-bottom: 0.55rem;
            border-bottom: 1px solid rgba(255, 255, 255, 0.09);
        }

        .glass-q {
            font-weight: 700;
            color: #f8fafc;
            font-size: 1.04rem;
            margin: 0;
        }

        .glass-tag {
            background: rgba(56, 189, 248, 0.15);
            border: 1px solid rgba(125, 211, 252, 0.30);
            color: #bae6fd;
            font-size: 0.74rem;
            font-weight: 600;
            padding: 0.2rem 0.6rem;
            border-radius: 999px;
            white-space: nowrap;
        }

        /* ------------------------------------------------------------------
           Glass Citation Box
           ------------------------------------------------------------------ */
        .glass-cite {
            background: rgba(30, 41, 59, 0.64);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, 0.13);
            border-radius: 14px;
            padding: 0.8rem 1rem;
            margin-top: 0.85rem;
            font-size: 0.87rem;
            line-height: 1.5;
            color: #cbd5e1;
        }

        .glass-cite-title {
            color: #f1f5f9;
            font-weight: 700;
            margin-bottom: 0.35rem;
            display: block;
        }

        /* ------------------------------------------------------------------
           Glass Section Helper Banner
           ------------------------------------------------------------------ */
        .glass-helper {
            background: rgba(15, 23, 42, 0.42);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, 0.11);
            border-radius: 14px;
            padding: 0.85rem 1.1rem;
            margin-bottom: 1rem;
            color: #cbd5e1;
            font-size: 0.92rem;
        }

        /* ------------------------------------------------------------------
           Glass Sidebar
           ------------------------------------------------------------------ */
        div[data-testid="stSidebar"] {
            background: rgba(9, 14, 28, 0.72) !important;
            backdrop-filter: blur(22px) saturate(165%) !important;
            -webkit-backdrop-filter: blur(22px) saturate(165%) !important;
            border-right: 1px solid rgba(255, 255, 255, 0.12) !important;
        }

        div[data-testid="stSidebar"] h1,
        div[data-testid="stSidebar"] h2,
        div[data-testid="stSidebar"] h3,
        div[data-testid="stSidebar"] label,
        div[data-testid="stSidebar"] p {
            color: #e2e8f0 !important;
        }

        /* ------------------------------------------------------------------
           Glass Forms & Inputs
           ------------------------------------------------------------------ */
        div[data-testid="stForm"] {
            background: rgba(15, 23, 42, 0.50);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border: 1px solid rgba(255, 255, 255, 0.14);
            border-radius: 18px;
            padding: 1.05rem 1.2rem;
            box-shadow: 0 10px 26px rgba(0, 0, 0, 0.28);
        }

        .stTextInput label,
        .stTextArea label,
        .stSlider label {
            color: #e2e8f0 !important;
            font-weight: 600 !important;
        }

        .stTextInput input,
        .stTextArea textarea {
            background: rgba(15, 23, 42, 0.74) !important;
            color: #f8fafc !important;
            border: 1px solid rgba(255, 255, 255, 0.16) !important;
            border-radius: 12px !important;
        }

        .stTextInput input:focus,
        .stTextArea textarea:focus {
            border-color: #818cf8 !important;
            box-shadow: 0 0 0 2px rgba(129, 140, 248, 0.25) !important;
        }

        .stTextInput input::placeholder,
        .stTextArea textarea::placeholder {
            color: #64748b !important;
        }

        /* ------------------------------------------------------------------
           Glass Buttons
           ------------------------------------------------------------------ */
        .stButton > button,
        .stFormSubmitButton > button {
            border-radius: 12px !important;
            font-weight: 600 !important;
            border: 1px solid rgba(255, 255, 255, 0.16) !important;
            transition: transform 0.15s ease, box-shadow 0.15s ease, background 0.15s ease;
        }

        .stButton > button:hover,
        .stFormSubmitButton > button:hover {
            transform: translateY(-1px);
            box-shadow: 0 8px 22px rgba(99, 102, 241, 0.34);
        }

        /* ------------------------------------------------------------------
           Glass Tabs Navigation
           ------------------------------------------------------------------ */
        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
            background: rgba(15, 23, 42, 0.50);
            backdrop-filter: blur(14px);
            -webkit-backdrop-filter: blur(14px);
            padding: 6px;
            border-radius: 16px;
            border: 1px solid rgba(255, 255, 255, 0.13);
            margin-bottom: 1rem;
        }

        .stTabs [data-baseweb="tab"] {
            border-radius: 11px;
            padding: 8px 16px;
            color: #cbd5e1;
            font-weight: 600;
            background: transparent;
        }

        .stTabs [aria-selected="true"] {
            background: rgba(99, 102, 241, 0.28) !important;
            color: #ffffff !important;
            border: 1px solid rgba(165, 180, 252, 0.38) !important;
        }

        /* ------------------------------------------------------------------
           Glass Expanders (Source Previews)
           ------------------------------------------------------------------ */
        div[data-testid="stExpander"] {
            background: rgba(15, 23, 42, 0.48);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, 0.12);
            border-radius: 14px !important;
            margin-bottom: 0.55rem;
        }

        div[data-testid="stExpander"] summary {
            color: #f1f5f9 !important;
            font-weight: 600;
        }
    </style>
    """


def apply_styles() -> None:
    """Inject the dark glassmorphism CSS into the active Streamlit page."""
    st.markdown(get_dark_glassmorphism_css(), unsafe_allow_html=True)


# ==============================================================================
# 4. SESSION STATE & INITIALIZATION HELPERS
# ==============================================================================
def build_default_store() -> SourceStore:
    """Create a SourceStore preloaded with helpful starter study notes."""
    store = SourceStore()
    store.add_source(
        "DBMS Core Notes",
        "A DBMS centrally manages data, reduces redundancy, improves consistency, and enforces access control. "
        "ER diagrams model entities (rectangles), attributes (ovals), and relationships (diamonds) with cardinalities like 1:1, 1:N, and M:N.",
    )
    return store


def init_session_state() -> None:
    """Initialize all required session state keys safely."""
    if "store" not in st.session_state:
        st.session_state.store = build_default_store()

    if "qa_history" not in st.session_state:
        st.session_state.qa_history = []

    if "summary_text" not in st.session_state:
        st.session_state.summary_text = ""

    if "quiz_text" not in st.session_state:
        st.session_state.quiz_text = ""


def reset_generated_outputs() -> None:
    """Clear stored Q&A history, summary, and quiz outputs."""
    st.session_state.qa_history.clear()
    st.session_state.summary_text = ""
    st.session_state.quiz_text = ""


def compute_workspace_stats(store: SourceStore, qa_history: list[dict[str, Any]]) -> dict[str, int]:
    """Compute summary counts for active sources, total words, and answered questions."""
    total_sources = len(store.sources)
    total_words = sum(len(source.content.split()) for source in store.sources)
    total_questions = len(qa_history)
    return {
        "sources": total_sources,
        "words": total_words,
        "questions": total_questions,
    }


def build_assistant() -> NotebookAssistant:
    """Instantiate NotebookAssistant using the configured default Gemini model."""
    return NotebookAssistant(model=DEFAULT_GEMINI_MODEL)


# ==============================================================================
# 5. UI RENDERING COMPONENTS
# ==============================================================================
def render_hero_banner() -> None:
    """Render the frosted-glass top hero banner."""
    st.markdown(
        """
        <div class="glass-hero">
            <span class="glass-badge">Dark Glassmorphism • Grounded Study Workspace</span>
            <h1>📓 NotebookLM Mini Studio</h1>
            <p>Ask source-grounded questions with citations, generate structured study summaries, and practice with custom quizzes.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_metrics_row(stats: dict[str, int]) -> None:
    """Render three glass metric cards showing workspace activity."""
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            f"""
            <div class="glass-metric">
                <div class="num">{stats["sources"]}</div>
                <div class="lbl">Active Sources</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            f"""
            <div class="glass-metric">
                <div class="num">{stats["words"]}</div>
                <div class="lbl">Study Words</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            f"""
            <div class="glass-metric">
                <div class="num">{stats["questions"]}</div>
                <div class="lbl">Questions Answered</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_sidebar(store: SourceStore) -> None:
    """Render the sidebar form for adding sources and the list of current sources."""
    with st.sidebar:
        st.markdown("### 📥 Add New Source")
        with st.form("add_source_form", clear_on_submit=True):
            src_title = st.text_input(
                "Source Title",
                placeholder="e.g., DBMS Lecture 03",
            )
            src_content = st.text_area(
                "Paste Notes or Study Material",
                height=155,
                placeholder="Write or paste lecture notes, reading material, or key concepts...",
            )
            submitted = st.form_submit_button("➕ Add to Notebook", use_container_width=True)

            if submitted:
                try:
                    added = store.add_source(src_title, src_content)
                    st.success(f"Added [{added.source_id}] {added.title}")
                except ValueError as exc:
                    st.error(str(exc))

        st.divider()
        st.markdown(f"### 📚 Sources ({len(store.sources)})")

        if store.sources:
            for src in store.sources:
                with st.expander(f"[{src.source_id}] {src.title}", expanded=False):
                    st.write(src.content)

            if st.button("🗑️ Clear All Sources", use_container_width=True):
                store.clear()
                reset_generated_outputs()
                st.rerun()
        else:
            st.info("No sources yet. Use the form above to add study material.")


def render_citations_html(citations: list[dict[str, Any]]) -> str:
    """Format matched citation dictionaries into a clean HTML block."""
    items_html = "<br>".join(
        f"• <b>[{cite['source_id']}] {cite['title']}</b>: {cite['excerpt']}"
        for cite in citations
    )
    return (
        f'<div class="glass-cite">'
        f'<span class="glass-cite-title">📌 Matched Citations</span>'
        f"{items_html}"
        f"</div>"
    )


def render_qa_tab(store: SourceStore, context: str) -> None:
    """Render Tab 1: Grounded Question & Answer with matched source citations."""
    st.markdown(
        '<div class="glass-helper">Ask questions directly about your uploaded sources. Answers stay grounded in your notes and show matched citations below.</div>',
        unsafe_allow_html=True,
    )

    with st.form("ask_question_form"):
        user_question = st.text_input(
            "Ask a question about your sources",
            placeholder="e.g., What are ER diagrams and cardinalities?",
        )
        ask_submitted = st.form_submit_button("✨ Get Grounded Answer", type="primary")

    if ask_submitted:
        cleaned_q = user_question.strip()
        if not cleaned_q:
            st.warning("Please enter a question first.")
        else:
            try:
                assistant = build_assistant()
                with st.spinner("Searching your sources and crafting an answer..."):
                    answer = assistant.ask_question(context, cleaned_q)
                citations = store.find_citations(cleaned_q)
                st.session_state.qa_history.append(
                    {
                        "question": cleaned_q,
                        "answer": answer,
                        "citations": citations,
                    }
                )
            except Exception as exc:
                st.error(f"Error: {exc}")

    if not st.session_state.qa_history:
        st.info("Ask a question above to see grounded answers with source citations.")
        return

    for idx, item in enumerate(reversed(st.session_state.qa_history), start=1):
        st.markdown(
            f"""
            <div class="glass-card">
                <div class="glass-card-header">
                    <div class="glass-q">❓ {item["question"]}</div>
                    <span class="glass-tag">Grounded Q&A</span>
                </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(item["answer"])

        if item["citations"]:
            st.markdown(render_citations_html(item["citations"]), unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)


def render_summary_tab(context: str) -> None:
    """Render Tab 2: Structured Study Summary generated from sources."""
    st.markdown(
        '<div class="glass-helper">Generate a structured study summary highlighting key concepts strictly from your active sources.</div>',
        unsafe_allow_html=True,
    )

    if st.button("✨ Generate Study Summary", type="primary"):
        try:
            assistant = build_assistant()
            with st.spinner("Summarizing your study sources..."):
                st.session_state.summary_text = assistant.generate_summary(context)
        except Exception as exc:
            st.error(f"Error: {exc}")

    if st.session_state.summary_text:
        st.markdown(
            """
            <div class="glass-card">
                <div class="glass-card-header">
                    <div class="glass-q">📝 Study Summary</div>
                    <span class="glass-tag">Source Overview</span>
                </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(st.session_state.summary_text)
        st.markdown("</div>", unsafe_allow_html=True)


def render_quiz_tab(context: str) -> None:
    """Render Tab 3: Practice Quiz generator with adjustable question count."""
    st.markdown(
        '<div class="glass-helper">Test your recall with custom practice questions created from your notes.</div>',
        unsafe_allow_html=True,
    )

    num_questions = st.slider(
        "Number of questions",
        min_value=3,
        max_value=10,
        value=5,
        step=1,
    )

    if st.button("🎯 Generate Practice Quiz", type="primary"):
        try:
            assistant = build_assistant()
            with st.spinner("Building your practice quiz..."):
                st.session_state.quiz_text = assistant.generate_quiz(
                    context,
                    num_questions=num_questions,
                )
        except Exception as exc:
            st.error(f"Error: {exc}")

    if st.session_state.quiz_text:
        st.markdown(
            """
            <div class="glass-card">
                <div class="glass-card-header">
                    <div class="glass-q">❓ Practice Quiz</div>
                    <span class="glass-tag">Self-Test</span>
                </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(st.session_state.quiz_text)
        st.markdown("</div>", unsafe_allow_html=True)


# ==============================================================================
# 6. MAIN APPLICATION ENTRYPOINT
# ==============================================================================
def main() -> None:
    """Run the NotebookLM Mini Studio Streamlit workspace."""
    apply_styles()
    init_session_state()

    store: SourceStore = st.session_state.store
    render_sidebar(store)
    render_hero_banner()

    stats = compute_workspace_stats(store, st.session_state.qa_history)
    render_metrics_row(stats)
    st.write("")

    if not store.sources:
        st.warning("Please add at least one source from the sidebar form to get started.")
        st.stop()

    context = store.build_context()

    tab_qa, tab_summary, tab_quiz = st.tabs(
        [
            "💬 Source Q&A & Citations",
            "📝 Study Summary",
            "❓ Practice Quiz",
        ]
    )

    with tab_qa:
        render_qa_tab(store, context)

    with tab_summary:
        render_summary_tab(context)

    with tab_quiz:
        render_quiz_tab(context)


if __name__ == "__main__":
    main()
