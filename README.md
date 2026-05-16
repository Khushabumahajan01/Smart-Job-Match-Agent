<<<<<<< HEAD
# Smart Job Match Agent

An AI-powered Job Recommendation REST API using FastAPI, Sentence-Transformers, and Google Gemini.

## Tech Stack
- **Backend API**: FastAPI
- **Embeddings**: `sentence-transformers` (all-MiniLM-L6-v2)
- **Similarity Search**: `scikit-learn` (Cosine Similarity)
- **LLM / Tool Calling**: Google Gemini 1.5 Flash
- **Deployment**: Vercel

## Local Setup

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd smart-job-match-agent
```

### 2. Create a virtual environment and activate it
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate
```

### 3. Install requirements
```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables
Create a `.env` file from the example and add your Gemini API key:
```bash
cp .env.example .env
```
Add your key inside `.env`: `GEMINI_API_KEY=your_key`

### 5. Run the Server
```bash
uvicorn api.index:app --reload
```
Open `http://127.0.0.1:8000/docs` in your browser to interact with the API.

## Sample Request
```bash
curl -X POST "http://127.0.0.1:8000/recommend" \
     -H "Content-Type: application/json" \
     -d '{"resume_text": "Python developer with FastAPI, NLP, RAG, LLM and AI agent experience"}'
```

## Deployment
This application is fully compatible with Vercel's serverless environment.
1. `npm install -g vercel`
2. `vercel login`
3. `vercel --prod`
4. Add `GEMINI_API_KEY` to Vercel's Environment Variables.
=======
# Smart-Job-Match-Agent
>>>>>>> 8e3348c05bc09ce5fe57a1b188b090f6baeeb746
