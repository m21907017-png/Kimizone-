import os
from pathlib import Path
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

load_dotenv(Path(__file__).resolve().parents[1] / ".env")

app = FastAPI(
    title=os.getenv("APP_NAME", "Kimizon AI"),
    version="0.1.0",
    description="Kimizon AI multi-capability assistant API",
)

origins = [x.strip() for x in os.getenv(
    "FRONTEND_ORIGINS", "http://localhost:5173"
).split(",") if x.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=12000)
    conversation_id: str | None = None

class GenerateRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=4000)
    aspect_ratio: str = "16:9"

@app.get("/")
def root():
    return {"name": "Kimizon AI", "status": "online", "version": "0.1.0"}

@app.get("/api/health")
def health():
    return {"ok": True, "service": "kimizon-api"}

@app.post("/api/chat")
def chat(body: ChatRequest):
    provider = os.getenv("CHAT_PROVIDER", "demo").lower()
    if provider == "demo":
        answer = (
            "Hello! I am Kimizon AI. The platform is running. "
            "Connect a chat model in the backend to enable full AI responses. "
            "For now, I can confirm that your message reached the Kimizon API."
        )
        return {"reply": answer, "conversation_id": body.conversation_id}
    raise HTTPException(
        status_code=501,
        detail="A chat provider adapter has not been implemented for this provider yet."
    )

@app.post("/api/images")
def generate_image(body: GenerateRequest):
    if not os.getenv("IMAGE_PROVIDER") or not os.getenv("IMAGE_API_KEY"):
        raise HTTPException(
            status_code=501,
            detail="Image generation is not configured yet. Add a provider adapter and server-side credentials."
        )
    raise HTTPException(status_code=501, detail="Image provider adapter is not implemented yet.")

@app.post("/api/videos")
def generate_video(body: GenerateRequest):
    if not os.getenv("VIDEO_PROVIDER") or not os.getenv("VIDEO_API_KEY"):
        raise HTTPException(
            status_code=501,
            detail="Video generation is not configured yet. Add a provider adapter and server-side credentials."
        )
    raise HTTPException(status_code=501, detail="Video provider adapter is not implemented yet.")
