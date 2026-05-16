import google.generativeai as genai
import os

def submit_job_explanation(job_id: int, explanation: str):
    """Submit a 2-sentence explanation for why a specific job is or isn't a strong fit for the candidate."""
    pass

def generate_reasoning(candidate: dict, jobs: list[dict]):
    model = genai.GenerativeModel("gemini-flash-latest", tools=[submit_job_explanation])
    jobs_summary = [{"id": j["id"], "title": j["title"], "company": j["company"], "skills": j.get("skills", [])} for j in jobs]
    
    prompt = f"""
    Candidate Profile: {candidate}
    Matched Jobs: {jobs_summary}
    
    Call the submit_job_explanation tool once for EACH matched job to explain why it is or isn't a strong fit for the candidate. Provide exactly 2 sentences per explanation. You must make multiple tool calls.
    """
    result = {}
    try:
        response = model.generate_content(prompt)
        for part in response.parts:
            if part.function_call and part.function_call.name == "submit_job_explanation":
                args = part.function_call.args
                # Cast to string safely
                jid = str(int(args.get("job_id", 0)))
                result[jid] = str(args.get("explanation", ""))
        return result
    except Exception as e:
        print("Reasoning error:", e)
        return result
