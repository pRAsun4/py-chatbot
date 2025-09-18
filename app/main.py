from fastapi import FastAPI
from app.routes import chatbotRoute

app = FastAPI(
    title="AI Chatbot API",
    description="Lightweight AI chatbot backend powered by Hugging Face API",
    version="1.0.0"
)

# Register routes
app.include_router(chatbotRoute.router)

@app.get("/")
async def root():
    return {"message": "AI Chatbot Backend is running 🚀"}
