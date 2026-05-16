import os
from dotenv import load_dotenv

load_dotenv()
import google.generativeai as genai
genai.configure(api_key=os.environ.get("GEMINI_API_KEY", ""))

from api.index import init_embeddings, jobs, parse_resume, get_embedding, rank_jobs, generate_reasoning, generate_question
import api.index

api.index.init_embeddings()

resume_text = "I am a Data Scientist with 3 years of experience. I have worked extensively with Python, SQL, Machine Learning, scikit-learn, and Pandas. I love building predictive models and have some experience with deep learning using PyTorch. I have a B.Tech in Computer Science."

try:
    candidate = parse_resume(resume_text)
    print("Candidate:", candidate)

    resume_embedding = get_embedding(resume_text)
    print("Resume embedding computed.")

    ranked = rank_jobs(resume_embedding, api.index.job_embeddings_cache, jobs)
    print("Ranked:", len(ranked))

    final_jobs = []
    for item in ranked:
        job = item["job"]
        final_jobs.append({
            "id": job["id"],
            "title": job["title"],
            "company": job["company"],
            "similarity_score": round(item["score"], 4),
            "explanation": ""
        })

    explanations = generate_reasoning(candidate, final_jobs)
    print("Explanations:", explanations)

    question = generate_question(candidate, final_jobs)
    print("Question:", question)
except Exception as e:
    import traceback
    traceback.print_exc()
