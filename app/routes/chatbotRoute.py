from fastapi import APIRouter, Request
from app.services.huggingface import query_huggingface
from app.storage.data_store import get_custom_data, set_custom_data

router = APIRouter()

@router.post("/chat")
async def chat(request: Request):
    body = await request.json()
    user_message = body.get("message")
    domain = body.get("domain", "default")

    custom_data = get_custom_data(domain)

    prompt = f"Context: {custom_data}\nUser: {user_message}\nBot:"
    response = query_huggingface(prompt)
    return {"reply": response}


# ✅ New endpoint for setting/updating website data
@router.post("/set-data")
async def set_data(request: Request):
    body = await request.json()
    domain = body.get("domain")
    data = body.get("data")

    if not domain or not data:
        return {"error": "Both 'domain' and 'data' are required"}

    set_custom_data(domain, data)
    return {"message": f"Custom data set for {domain}"}
