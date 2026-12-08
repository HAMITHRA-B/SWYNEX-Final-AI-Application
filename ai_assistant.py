
import os
import streamlit as st
from google import genai


def get_api_key():
    """Read Gemini API key securely."""

    try:
        key = st.secrets.get("GEMINI_API_KEY", "")
        if key:
            return key
    except Exception:
        pass

    return os.getenv("GEMINI_API_KEY", "")


def generate_answer(
    question,
    level="Beginner",
    answer_style="Step-by-step"
):
    """Generate student-friendly answers using Gemini API."""

    if not question or not question.strip():
        raise ValueError("Please enter a question.")

    api_key = get_api_key()

    if not api_key:
        raise ValueError(
            "Gemini API key not found. "
            "Configure GEMINI_API_KEY in Streamlit secrets."
        )

    prompt = f"""
You are a helpful AI Study Assistant for students.

Explain the answer at this level: {level}.

Use this answer style: {answer_style}.

Be accurate, clear, and student-friendly.
Define important terms.
If the question is unclear, briefly ask for clarification.

Question: {question.strip()}
"""

    client = genai.Client(api_key=api_key)

    model = os.getenv(
        "GEMINI_MODEL",
        "gemini-3.5-flash-lite"
    )

    response = client.interactions.create(
        model=model,
        input=prompt
    )

    answer = getattr(response, "output_text", None)

    if not answer:
        raise RuntimeError(
            "The AI API returned no text. Please try again."
        )

    return answer
