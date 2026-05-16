# Smart Job Match Agent - Writeup

## 1. Design Choices
For semantic similarity, I selected Google Gemini's `text-embedding-004` API over locally loaded models like `sentence-transformers/all-MiniLM-L6-v2`. While the assignment suggested classical ML/local embeddings, Vercel's free tier imposes strict memory (1024MB) and deployment size (250MB) limits. The PyTorch dependency alone exceeds 1.5GB. Thus, using an API-based embedding service was the only practical way to ensure a reliable deployment on Vercel without OOM errors. I compute the cosine similarity using standard Python math to avoid bloated library dependencies like `scikit-learn` or `numpy` entirely, minimizing the package footprint.

## 2. Agentic Architecture
My agent architecture actively utilizes Gemini's native Tool Calling capabilities (`tools=[]` param). 
- **Parser Agent**: The model is provided an `extract_resume_info` function and instructed to call it. It structures the text and executes the function call dynamically.
- **Reasoning Agent**: Rather than outputting a blob of JSON, the model is given a `submit_job_explanation(job_id, explanation)` tool and instructed to call it *multiple times* (once per job). This cleanly separates the task of explaining each match into parallel tool calls, making the extraction deterministic.
- **Failure modes**: If the LLM generates a malformed tool call, or refuses to call the tool because of unclear resume text, the agent defaults to empty states or generic explanations rather than breaking the application.

## 3. Honest Weaknesses
- **Cold Starts**: Generating embeddings on the fly means the very first request triggers a batch embed for all 50 jobs, causing a 2-3s cold start latency on Vercel. Subsequent calls within the same worker use the cached array.
- **Noisy Resumes**: Highly unstructured resumes might cause the parser agent's tool call to hallucinate missing fields (e.g. extrapolating 0 years of experience if none is explicitly written).
- **Scale Limits**: If we scaled to 10,000 requests, Vercel's serverless concurrency would handle traffic, but we would hit Gemini API rate limits instantly. 

## 4. Next Steps
If I had two more days, the single highest-impact improvement would be migrating the job dataset to a vector database (like Pinecone or Qdrant) and implementing caching. A vector DB scales similarity search natively, removing the need to compute embeddings array and cosine similarity in the request path, which drops latency and API costs significantly.
