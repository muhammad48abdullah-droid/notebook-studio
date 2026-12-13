import os
from google import genai
from google.genai import types

GROUNDED_SYSTEM_PROMPT = """You are a NotebookLM-style study and research assistant.
Answer strictly using the provided Sources.
Rules:
1. Rely ONLY on the provided Sources. Do not invent facts outside them.
2. Reference sources inline like [S1], [S2] when stating points from them.
3. If the answer is not in the provided Sources, clearly state that it is not found in the current sources.
4. Keep responses clear, structured, and easy to study.
"""


class NotebookAssistant:
    def __init__(self, model: str = "gemini-3.5-flash-lite"):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY is not set. Please add it to .env or Streamlit Secrets.")
        self.client = genai.Client(api_key=api_key)
        self.model = model

    def _generate(self, system_instruction: str, prompt: str, temperature: float = 0.2) -> str:
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=temperature,
            ),
        )
        return (response.text or "").strip()

    def ask_question(self, context: str, question: str) -> str:
        prompt = f"Sources:\n{context}\n\nQuestion:\n{question}"
        return self._generate(GROUNDED_SYSTEM_PROMPT, prompt, temperature=0.1)

    def generate_summary(self, context: str) -> str:
        prompt = (
            f"Sources:\n{context}\n\n"
            "Create a concise structured summary with key bullet points and main takeaways based ONLY on these sources."
        )
        return self._generate(GROUNDED_SYSTEM_PROMPT, prompt, temperature=0.2)

    def generate_quiz(self, context: str, num_questions: int = 5) -> str:
        prompt = (
            f"Sources:\n{context}\n\n"
            f"Create {num_questions} short study questions with clear answers based ONLY on these sources."
        )
        return self._generate(GROUNDED_SYSTEM_PROMPT, prompt, temperature=0.3)
