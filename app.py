import streamlit as st
from dotenv import load_dotenv
from gemini_assistant import NotebookAssistant
from source_store import SourceStore
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.gemini_assistant import NotebookAssistant
from src.source_store import SourceStore

load_dotenv()

st.set_page_config(page_title="NotebookLM Mini Studio", page_icon="📓", layout="wide")
st.title("📓 NotebookLM Mini Studio")
st.caption("اپنے نوٹس/سورسز فارم میں شامل کریں، حوالہ جات کے ساتھ سوال پوچھیں، اور سمری یا کوئز بنائیں۔")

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
    st.header("📥 سورس فارم (Add Source)")
    with st.form("add_source_form", clear_on_submit=True):
        src_title = st.text_input("سورس کا عنوان (Title)", placeholder="مثلاً: DBMS Lecture 03")
        src_content = st.text_area(
            "نوٹس یا ٹیکسٹ پیسٹ کریں",
            height=160,
            placeholder="یہاں اپنے لیکچر نوٹس یا متن لکھیں...",
        )
        submitted = st.form_submit_button("➕ سورس شامل کریں", use_container_width=True)
        if submitted:
            try:
                added = store.add_source(src_title, src_content)
                st.success(f"شامل ہو گیا: [{added.source_id}] {added.title}")
            except ValueError as e:
                st.error(str(e))

    st.divider()
    st.subheader(f"📚 موجودہ سورسز ({len(store.sources)})")
    if store.sources:
        for s in store.sources:
            with st.expander(f"[{s.source_id}] {s.title}"):
                st.write(s.content)
        if st.button("🗑️ تمام سورسز صاف کریں", use_container_width=True):
            store.clear()
            st.session_state.qa_history.clear()
            st.rerun()
    else:
        st.info("ابھی کوئی سورس موجود نہیں۔ اوپر فارم سے سورس ایڈ کریں۔")

if not store.sources:
    st.warning("شروع کرنے کے لیے سائیڈ بار کے فارم سے کم از کم ایک سورس ایڈ کریں۔")
    st.stop()

context = store.build_context()

tab1, tab2, tab3 = st.tabs([
    "💬 1. سورس Q&A + حوالے",
    "📝 2. اسٹڈی سمری",
    "❓ 3. پریکٹس کوئز",
])

with tab1:
    with st.form("ask_question_form"):
        user_q = st.text_input(
            "اپنے سورسز سے سوال پوچھیں:",
            placeholder="مثلاً: ER diagram mein entities aur cardinalities kya hain?",
        )
        ask_btn = st.form_submit_button("🔍 جواب حاصل کریں", type="primary")

    if ask_btn:
        if not user_q.strip():
            st.warning("براہ کرم کوئی سوال لکھیں۔")
        else:
            try:
                assistant = NotebookAssistant()
                with st.spinner("سورسز سے جواب تیار ہو رہا ہے..."):
                    answer = assistant.ask_question(context, user_q.strip())
                citations = store.find_citations(user_q.strip())
                st.session_state.qa_history.append(
                    {"question": user_q.strip(), "answer": answer, "citations": citations}
                )
            except Exception as e:
                st.error(f"خرابی: {e}")

    for item in reversed(st.session_state.qa_history):
        st.markdown(f"**سوال:** {item['question']}")
        st.markdown(item["answer"])
        if item["citations"]:
            st.markdown("**📌 متعلقہ حوالے (Citations):**")
            for c in item["citations"]:
                st.caption(f"[{c['source_id']}] **{c['title']}** — {c['excerpt']}")
        st.divider()

with tab2:
    if st.button("✨ مکمل سمری بنائیں", type="primary"):
        try:
            assistant = NotebookAssistant()
            with st.spinner("سمری تیار ہو رہی ہے..."):
                summary = assistant.generate_summary(context)
            st.markdown(summary)
        except Exception as e:
            st.error(f"خرابی: {e}")

with tab3:
    num_q = st.slider("سوالات کی تعداد", min_value=3, max_value=10, value=5)
    if st.button("🎯 کوئز تیار کریں", type="primary"):
        try:
            assistant = NotebookAssistant()
            with st.spinner("کوئز بن رہا ہے..."):
                quiz = assistant.generate_quiz(context, num_questions=num_q)
            st.markdown(quiz)
        except Exception as e:
            st.error(f"خرابی: {e}")
