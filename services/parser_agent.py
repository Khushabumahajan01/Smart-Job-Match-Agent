import google.generativeai as genai
import os

def extract_resume_info(name: str, skills: list[str], experience_years: float, preferred_roles: list[str], education: str):
    """Extracts structured fields from the raw resume text."""
    pass

def parse_resume(resume_text: str):
    model = genai.GenerativeModel("gemini-flash-latest", tools=[extract_resume_info])
    try:
        response = model.generate_content(
            f"Parse this resume and call the extract_resume_info tool with the data.\nResume:\n{resume_text}"
        )
        for part in response.parts:
            if part.function_call and part.function_call.name == "extract_resume_info":
                args = part.function_call.args
                # Explicitly cast to native Python types to avoid Protobuf serialization issues in FastAPI
                return {
                    "name": str(args.get("name", "Unknown")),
                    "skills": [str(x) for x in args.get("skills", [])],
                    "experience_years": float(args.get("experience_years", 0.0)),
                    "preferred_roles": [str(x) for x in args.get("preferred_roles", [])],
                    "education": str(args.get("education", "Unknown"))
                }
    except Exception as e:
        print(f"Parsing error: {e}")
    return {"name": "Unknown", "skills": [], "experience_years": 0.0, "preferred_roles": [], "education": "Unknown"}
