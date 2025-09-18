import os
from dotenv import load_dotenv

load_dotenv()

HF_API_KEY = os.getenv("HF_API_KEY")
MODEL_ID = os.getenv("MODEL_ID", "gpt2")
HF_API_URL = f"https://api-inference.huggingface.co/models/{MODEL_ID}"
