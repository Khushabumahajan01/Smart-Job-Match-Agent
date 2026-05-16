from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
from dotenv import load_dotenv

load_dotenv()
import google.generativeai as genai
genai.configure(api_key=os.environ.get("GEMINI_API_KEY", ""))

from utils.load_jobs import get_jobs
from services.embedding_service import get_embedding, get_embeddings_batch
from utils.similarity import rank_jobs
from services.parser_agent import parse_resume
from services.question_agent import generate_question
from services.reasoning_agent import generate_reasoning

app = FastAPI()

jobs = get_jobs()
job_texts = [
    f"{job['title']} {job['description']} {' '.join(job.get('skills', []))} {job.get('domain', '')} {job.get('location', '')}"
    for job in jobs
]

job_embeddings_cache = []

def init_embeddings():
    global job_embeddings_cache
    if not job_embeddings_cache:
        job_embeddings_cache = get_embeddings_batch(job_texts)

class ResumeRequest(BaseModel):
    resume_text: str

class RefineRequest(BaseModel):
    resume_text: str
    clarifying_question: str
    candidate_answer: str

@app.get("/")
def home():
    return {"message": "Smart Job Match Agent Running"}

@app.post("/recommend")
def recommend(req: ResumeRequest):
    try:
        if not req.resume_text.strip():
            raise HTTPException(status_code=400, detail="Resume empty")
        
        init_embeddings()

        candidate = parse_resume(req.resume_text)
        resume_embedding = get_embedding(req.resume_text)
        
        ranked = rank_jobs(resume_embedding, job_embeddings_cache, jobs)
        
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
        
        for job in final_jobs:
            job_id_str = str(job["id"])
            job["explanation"] = explanations.get(job_id_str, f"Strong alignment based on profile.")

        question = generate_question(candidate, final_jobs)

        return {
            "candidate": candidate,
            "ranked_jobs": final_jobs,
            "clarifying_question": question
        }
    except Exception as e:
        import traceback
        return {"error": str(e), "traceback": traceback.format_exc()}

@app.post("/refine")
def refine(req: RefineRequest):
    if not req.resume_text.strip():
        raise HTTPException(status_code=400, detail="Resume empty")
        
    init_embeddings()

    combined_text = f"{req.resume_text}\n\nQ: {req.clarifying_question}\nA: {req.candidate_answer}"
    
    candidate = parse_resume(combined_text)
    resume_embedding = get_embedding(combined_text)
    
    ranked = rank_jobs(resume_embedding, job_embeddings_cache, jobs)
    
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
    
    for job in final_jobs:
        job_id_str = str(job["id"])
        job["explanation"] = explanations.get(job_id_str, "Match improved based on additional context.")

    return {
        "ranked_jobs": final_jobs,
        "reasoning": "The ranking was updated to incorporate the candidate's clarifying answer, adjusting scores to better reflect their true capabilities and preferences."
    }
