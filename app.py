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

# Glassmorphism Styling
st.markdown(
    """
    <style>
        .stApp {
            background:
                radial-gradient(circle at 12% 18%, rgba(99, 102, 241, 0.28), transparent 36%),
                radial-gradient(circle at 88% 14%, rgba(236, 72, 153, 0.22), transparent 34%),
                radial-gradient(circle at 75% 85%, rgba(20, 184, 166, 0.24), transparent 38%),
                linear-gradient(135deg, #eef2ff 0%, #f8fafc 50%, #fce7f3 100%);
            background-attachment: fixed;
        }

        .glass-hero {
            background: rgba(255, 255, 255, 0.42);
            backdrop-filter: blur(18px) saturate(160%);
            -webkit-backdrop-filter: blur(18px) saturate(160%);
            border: 1px solid rgba(255, 255, 255, 0.65);
            border-radius: 22px;
            padding: 1.75rem 2rem;
            margin-bottom: 1.25rem;
            box-shadow:
                0 16px 40px rgba(30, 41, 59, 0.08),
                inset 0 1px 0 rgba(255, 255, 255, 0.8);
        }

        .glass-hero h1 {
            color: #0f172a !important;
            font-size: 2.05rem !important;
            font-weight: 800 !important;
            margin: 0 0 0.4rem 0 !important;
            letter-spacing: -0.02em;
        }

        .glass-hero p {
            color: #334155 !important;
            margin: 0 !important;
            font-size: 1rem !important;
        }

        .glass-metric {
            background: rgba(255, 255, 255, 0.45);
            backdrop-filter: blur(14px) saturate(150%);
            -webkit-backdrop-filter: blur(14px) saturate(150%);
            border: 1px solid rgba(255, 255, 255, 0.65);
            border-radius: 18px;
            padding: 0.95rem 1.1rem;
            text-align: center;
            box-shadow:
                0 8px 24px rgba(15, 23, 42, 0.06),
                inset 0 1px 0 rgba(255, 255, 255, 0.85);
        }

        .glass-metric .num {
            font-size: 1.4rem;
            font-weight: 800;
            color: #4338ca;
        }

        .glass-metric .lbl {
            font-size: 0.82rem;
            font-weight: 600;
            color: #475569;
            margin-top: 0.15rem;
        }

        .glass-card {
            background: rgba(255, 255, 255, 0.48);
            backdrop-filter: blur(16px) saturate(155%);
            -webkit-backdrop-filter: blur(16px) saturate(155%);
            border: 1px solid rgba(255, 255, 255, 0.68);
            border-left: 4px solid rgba(79, 70, 229, 0.75);
            border-radius: 18px;
            padding: 1.2rem 1.35rem;
            margin-bottom: 1rem;
            box-shadow:
                0 10px 28px rgba(15, 23, 42, 0.06),
                inset 0 1px 0 rgba(255, 255, 255, 0.85);
        }

        .glass-q {
            font-weight: 700;
            color: #0f172a;
            font-size: 1.03rem;
            margin-bottom: 0.55rem;
        }

        .glass-cite {
            background: rgba(255, 255, 255, 0.55);
            backdrop-filter: blur(10px);
            -webkit-backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.72);
            border-radius: 12px;
            padding: 0.7rem 0.9rem;
            margin-top: 0.75rem;
            font-size: 0.86rem;
            color: #1e293b;
        }

        div[data-testid="stSidebar"] {
            background: rgba(255, 255, 255, 0.46) !important;
            backdrop-filter: blur(20px) saturate(160%) !important;
            -webkit-backdrop-filter: blur(20px) saturate(160%) !important;
            border-right: 1px solid rgba(255, 255, 255, 0.65) !important;
        }

        div[data-testid="stForm"] {
            background: rgba(255, 255, 255, 0.44);
            backdrop-filter: blur(14px);
            -webkit-backdrop-filter: blur(14px);
            border: 1px solid rgba(255, 255, 255, 0.65);
            border-radius: 18px;
            padding:
