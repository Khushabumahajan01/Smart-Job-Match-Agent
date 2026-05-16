import requests

data = {
  "resume_text": "I am a Data Scientist with 3 years of experience. I have worked extensively with Python, SQL, Machine Learning, scikit-learn, and Pandas. I love building predictive models and have some experience with deep learning using PyTorch. I have a B.Tech in Computer Science."
}

res = requests.post("http://127.0.0.1:8001/recommend", json=data)
print("Status Code:", res.status_code)
print("Response JSON:")
print(res.text)
