from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from app.models import ChatRequest, ChatResponse
from app.services.retriever import DocumentRetriever
from app.services.llm import LLMService

router = APIRouter()
retriever = DocumentRetriever()
llm_service = LLMService()


@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest):
    docs = await retriever.retrieve(request.message, k=5)
    response = await llm_service.generate(
        question=request.message,
        context_docs=docs,
        history=request.history,
    )
    return response


@router.post("/stream")
async def chat_stream(request: ChatRequest):
    docs = await retriever.retrieve(request.message, k=5)

    async def generate():
        async for chunk in llm_service.stream(request.message, docs, request.history):
            yield f"data: {chunk}\n\n"
        yield "data: [DONE]\n\n"

    return StreamingResponse(generate(), media_type="text/event-stream")
