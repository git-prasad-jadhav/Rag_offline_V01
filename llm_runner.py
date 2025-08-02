import requests

def generate_answer(context, question):
    prompt = f"Context:\n{context}\n\nQuestion: {question}\nAnswer:"
    
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "mistral",  # or "mistral:instruct"
            "prompt": prompt,
            "stream": False
        }
    )
    
    data = response.json()
    return data.get("response", "").strip()
