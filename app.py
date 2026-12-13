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

# Dark Glassmorphism Styling
st.markdown(
    """
    <style>
        .stApp {
            background:
                radial-gradient(circle at 14% 16%, rgba(99, 102, 241, 0.26), transparent 38%),
                radial-gradient(circle at 86% 18%, rgba(168, 85, 247, 0.22), transparent 36%),
                radial-gradient(circle at 72% 84%, rgba(14, 165, 233, 0.20), transparent 40%),
                linear-gradient(145deg, #070b14 0%, #0d1326 52%, #120d26 100%);
            background-attachment: fixed;
            color: #e2e8f0;
        }

        .hero-card {
            background: rgba(15, 23, 42, 0.56);
            backdrop-filter: blur(18px) saturate(160%);
            -webkit-backdrop-filter: blur(18px) saturate(160%);
            border: 1px solid rgba(255, 255, 255, 0.14);
            border-radius: 20px;
            padding: 1.65rem 2rem;
            box-shadow:
                0 16px 40px rgba(0, 0, 0, 0.45),
                inset 0 1px 0 rgba(255, 255, 255, 0.12);
            margin-bottom: 1.25rem;
        }

        .hero-card h1 {
            color: #f8fafc !important;
            font-size: 2rem !important;
            margin: 0 0 0.35rem 0 !important;
            font-weight: 700 !important;
        }

        .hero-card p {
            color: #cbd5e1 !important;
            margin: 0 !important;
            font-size: 1rem !important;
        }

        .metric-pill {
            background: rgba(15, 23, 42, 0.52);
            backdrop-filter: blur(14px) saturate(150%);
            -webkit-backdrop-filter: blur(14px) saturate(150%);
            border: 1px solid rgba(255, 255, 255, 0.14);
            border-radius: 16px;
            padding: 0.9rem 1rem;
            text-align: center;
            box-shadow:
                0 10px 26px rgba(0, 0, 0, 0.32),
                inset 0 1px 0 rgba(255, 255, 255, 0.10);
        }

        .metric-pill .num {
            font-size: 1.38rem;
            font-weight: 700;
            color: #a5b4fc;
        }

        .metric-pill .lbl {
            font-size: 0.82rem;
            color: #94a3b8;
            margin-top: 0.15rem;
        }

        .qa-card {
            background: rgba(15, 23, 42, 0.58);
            backdrop-filter: blur(16px) saturate(155%);
            -webkit-backdrop-filter: blur(16px) saturate(155%);
            border: 1px solid rgba(255, 255, 255, 0.14);
            border-left: 4px solid #818cf8;
            border-radius: 16px;
            padding: 1.2rem 1.35rem;
            margin-bottom: 1rem;
            box-shadow:
                0 12px 30px rgba(0, 0, 0, 0.35),
                inset 0 1px 0 rgba(255, 255, 255, 0.09);
        }

        .qa-q {
            font-weight: 700;
            color: #f8fafc;
            font-size: 1.03rem;
            margin-bottom: 0.55rem;
        }

        .cite-box {
            background: rgba(30, 41, 59, 0.62);
            backdrop-filter: blur(10px);
            -webkit-backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.12);
            border-radius: 12px;
            padding: 0.7rem 0.9rem;
            margin-top: 0.7rem;
            font-size: 0.86rem;
            color: #cbd5e1;
        }

        div[data-testid="stSidebar"] {
            background: rgba(10, 15, 30, 0.68) !important;
            backdrop-filter: blur(20px) saturate(160%) !important;
            -webkit-backdrop-filter: blur(20px) saturate(160%) !important;
            border-right: 1px solid rgba(255, 255, 255, 0.12) !important;
        }

        div[data-testid="stForm"] {
            background: rgba(15, 23, 42, 0.48);
            backdrop-filter: blur(14px);
            -webkit-backdrop-filter: blur(14px);
            border: 1px solid rgba(255, 255, 255, 0.13);
            border-radius: 16px;
            padding: 1rem 1.15rem;
        }

        .stTextInput input, .stTextArea textarea {
            background: rgba(15, 23, 42, 0.72) !important;
            color: #f8fafc !important;
            border: 1px solid rgba(255, 255, 255, 0.16) !important;
            border-radius: 11px !important;
        }

        .stButton > button, .stFormSubmitButton > button {
            border-radius: 11px !important;
            font-weight: 600 !important;
            transition: transform 0.15s ease, box-shadow 0.15s ease;
        }

        .stButton > button:hover, .stFormSubmitButton > button:hover {
            transform: translateY(-1px);
            box-shadow: 0 8px 20px rgba(99, 102, 241, 0.30);
        }

        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
            background: rgba(15, 23, 42, 0.48);
            backdrop-filter: blur(12px);
            padding: 6px;
            border-radius: 14px;
            border: 1px solid rgba(255, 255, 255, 0.12);
        }

        .stTabs [data-baseweb="
