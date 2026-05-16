import json
import os

def get_jobs():
    jobs_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "jobs.json")
    with open(jobs_path, "r", encoding="utf-8") as f:
        jobs_data = json.load(f)
    return jobs_data
