from typing import List, AsyncGenerator
import json
from urllib.request import urlopen
from urllib.error import URLError
from langchain_openai import ChatOpenAI
from langchain_community.chat_models import ChatOllama
from langchain.schema import Document, HumanMessage, AIMessage, SystemMessage
from app.models import ChatResponse, Source, ChatMessage
from app.config import settings

SYSTEM_PROMPT = """You are a helpful assistant that answers questions based on the provided document context.
Always cite your sources. If the answer is not in the context, say so clearly.
Be concise and accurate."""


class LLMService:
    def __init__(self):
        provider = settings.LLM_PROVIDER.strip().lower()
        openai_configured = bool(settings.OPENAI_API_KEY) and not settings.OPENAI_API_KEY.startswith("sk-placeholder")

        if provider == "ollama":
            model = self._resolve_ollama_model()
            self.configured = model is not None
            self.provider_error = None if model else "Ollama is not running or no Ollama models are installed."
            self.llm = ChatOllama(
                model=model,
                base_url=settings.OLLAMA_BASE_URL,
                temperature=0.1,
            ) if model else None
        elif provider == "openai" and openai_configured:
            self.configured = True
            self.llm = ChatOpenAI(
                model="gpt-4o",
                api_key=settings.OPENAI_API_KEY,
                temperature=0.1,
                streaming=True,
            )
        else:
            self.configured = False
            self.llm = None
            self.provider_error = "Set LLM_PROVIDER=ollama or configure OPENAI_API_KEY."

    def _resolve_ollama_model(self) -> str | None:
        try:
            with urlopen(f"{settings.OLLAMA_BASE_URL.rstrip('/')}/api/tags", timeout=3) as response:
                data = json.loads(response.read().decode("utf-8"))
        except (URLError, TimeoutError, json.JSONDecodeError):
            return None

        available = {model["name"] for model in data.get("models", [])}
        configured = settings.OLLAMA_MODEL
        if configured in available:
            return configured
        if f"{configured}:latest" in available:
            return f"{configured}:latest"

        # Prefer the requested model if it becomes available later; otherwise use an installed model.
        for preferred in ("llama3.2", "llama3.2:latest", "qwen2.5-coder:1.5b"):
            if preferred in available:
                return preferred
        return next(iter(available), None)

    def _build_messages(self, question: str, context_docs: List[Document], history: List[ChatMessage]):
        context = "\n\n".join(
            f"[Source: {d.metadata.get('filename', 'unknown')}, chunk {i+1}]\n{d.page_content}"
            for i, d in enumerate(context_docs)
        )
        messages = [SystemMessage(content=SYSTEM_PROMPT)]
        messages.append(SystemMessage(content=f"Context:\n{context}"))
        for msg in history[-6:]:  # keep last 3 turns
            if msg.role == "user":
                messages.append(HumanMessage(content=msg.content))
            else:
                messages.append(AIMessage(content=msg.content))
        messages.append(HumanMessage(content=question))
        return messages

    async def generate(self, question: str, context_docs: List[Document], history: List[ChatMessage]) -> ChatResponse:
        if not self.configured:
            sources = [
                Source(
                    document=d.metadata.get("filename", "unknown"),
                    page=d.metadata.get("page"),
                    excerpt=d.page_content[:200],
                )
                for d in context_docs
            ]
            return ChatResponse(
                answer=f"AI answers are unavailable: {self.provider_error}",
                sources=sources,
                session_id="",
            )
        messages = self._build_messages(question, context_docs, history)
        try:
            response = await self.llm.ainvoke(messages)
        except Exception as exc:
            return ChatResponse(
                answer=f"Could not generate an answer with the local Ollama model: {exc}",
                sources=[
                    Source(
                        document=d.metadata.get("filename", "unknown"),
                        page=d.metadata.get("page"),
                        excerpt=d.page_content[:200],
                    )
                    for d in context_docs
                ],
                session_id="",
            )
        sources = [
            Source(
                document=d.metadata.get("filename", "unknown"),
                page=d.metadata.get("page"),
                excerpt=d.page_content[:200],
            )
            for d in context_docs
        ]
        return ChatResponse(answer=response.content, sources=sources, session_id="")

    async def stream(self, question: str, context_docs: List[Document], history: List[ChatMessage]) -> AsyncGenerator[str, None]:
        if not self.configured:
            yield f"AI answers are unavailable: {self.provider_error}"
            return
        messages = self._build_messages(question, context_docs, history)
        async for chunk in self.llm.astream(messages):
            if chunk.content:
                yield chunk.content
