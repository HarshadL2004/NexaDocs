from pydantic import BaseModel
from typing import List, Optional


class ChatMessage(BaseModel):
    role: str  # "user" or "assistant"
    content: str


class ChatRequest(BaseModel):
    session_id: str
    message: str
    history: List[ChatMessage] = []


class Source(BaseModel):
    document: str
    page: Optional[int] = None
    excerpt: str


class ChatResponse(BaseModel):
    answer: str
    sources: List[Source]
    session_id: str


class UploadResponse(BaseModel):
    file_id: str
    filename: str
    chunks_indexed: int
    message: str
