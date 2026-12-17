from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import upload, chat
from app.config import settings

app = FastAPI(
    title="RAG Document Chat API",
    description="Chat with your documents using Retrieval-Augmented Generation",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload.router, prefix="/api/upload", tags=["upload"])
app.include_router(chat.router, prefix="/api/chat", tags=["chat"])


@app.get("/")
def root():
    return {"name": "NexaDocs API", "status": "ok", "docs": "/docs"}


@app.get("/health")
def health_check():
    return {"status": "ok", "version": "1.0.0"}
