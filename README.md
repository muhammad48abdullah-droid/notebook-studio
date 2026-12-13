# NotebookLM Mini Studio

A NotebookLM-inspired study and research Streamlit web app built with Google Gemini (`google-genai`), featuring:
1. **Source-Grounded Q&A** with inline source references (`[S1]`, `[S2]`) and matched excerpts.
2. **Study Summary Generator** grounded strictly in added sources.
3. **Practice Quiz Generator** with adjustable question count.

## Run Locally

```bash
pip install -r requirements.txt
cp .env.example .env
# Add your GEMINI_API_KEY to .env
streamlit run app.py
```

## Deploy to Streamlit Community Cloud

1. Push this repository to GitHub (do not commit `.env` with real secrets).
2. Open [share.streamlit.io](https://share.streamlit.io), select your repository and `app.py`.
3. Add `GEMINI_API_KEY = "your_key"` under **Advanced settings -> Secrets** and deploy.
