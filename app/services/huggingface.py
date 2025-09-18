import requests
from app.config import HF_API_KEY, HF_API_URL

headers = {"Authorization": f"Bearer {HF_API_KEY}"}

def query_huggingface(prompt: str) -> str:
    payload = {"inputs": prompt}
    response = requests.post(HF_API_URL, headers=headers, json=payload)
    
    if response.status_code != 200:
        return "Error: Unable to fetch response."
    
    data = response.json()
    if isinstance(data, list) and len(data) > 0:
        return data[0].get("generated_text", "")
    return str(data)
