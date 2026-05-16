import google.generativeai as genai
import os

def get_embedding(text: str) -> list[float]:
    if not text.strip():
        return [0.0] * 768
    response = genai.embed_content(
        model="models/gemini-embedding-2",
        content=text
    )
    return response['embedding']

import time

def get_embeddings_batch(texts: list[str]) -> list[list[float]]:
    if not texts: return []
    all_embeddings = []
    chunk_size = 10
    for i in range(0, len(texts), chunk_size):
        chunk = texts[i:i + chunk_size]
        try:
            response = genai.embed_content(
                model="models/gemini-embedding-2",
                content=chunk
            )
            all_embeddings.extend(response['embedding'])
            time.sleep(1)
        except Exception as e:
            print(f"Embedding batch error: {e}")
            # Append empty vectors as fallback if rate limited
            all_embeddings.extend([[0.0] * 768] * len(chunk))
    return all_embeddings
