import google.generativeai as genai
import os

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-flash-latest")

def generate_question(candidate, jobs):
    prompt = f"""
    Candidate:
    {candidate}

    Top matched jobs:
    {jobs}

    Generate ONE smart clarifying question.
    Avoid generic questions.
    """
    response = model.generate_content(prompt)
    return response.text.strip()
