import math

def cosine_similarity(vec1, vec2):
    dot = sum(a*b for a, b in zip(vec1, vec2))
    mag1 = math.sqrt(sum(a*a for a in vec1))
    mag2 = math.sqrt(sum(b*b for b in vec2))
    if mag1 * mag2 == 0: return 0
    return dot / (mag1 * mag2)

def rank_jobs(resume_embedding, job_embeddings, jobs):
    ranked = []
    for idx, job_emb in enumerate(job_embeddings):
        score = cosine_similarity(resume_embedding, job_emb)
        ranked.append({
            "job": jobs[idx],
            "score": score
        })
    ranked.sort(key=lambda x: x["score"], reverse=True)
    return ranked[:5]
