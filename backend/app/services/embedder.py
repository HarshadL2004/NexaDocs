import io
from typing import Tuple
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from app.config import settings


class DocumentEmbedder:
    def __init__(self):
        if settings.OPENAI_API_KEY and not settings.OPENAI_API_KEY.startswith("sk-placeholder"):
            self.embeddings = OpenAIEmbeddings(api_key=settings.OPENAI_API_KEY)
        else:
            self.embeddings = HuggingFaceEmbeddings(
                model_name="sentence-transformers/all-MiniLM-L6-v2"
            )
        self.splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        self.vectorstore = Chroma(
            persist_directory=settings.CHROMA_PERSIST_DIR,
            embedding_function=self.embeddings,
        )

    async def embed_document(self, file_id: str, filename: str, content: bytes, content_type: str) -> int:
        text = self._extract_text(content, content_type)
        chunks = self.splitter.create_documents(
            [text],
            metadatas=[{"file_id": file_id, "filename": filename}],
        )
        self.vectorstore.add_documents(chunks)
        return len(chunks)

    def _extract_text(self, content: bytes, content_type: str) -> str:
        if content_type == "text/plain":
            return content.decode("utf-8", errors="ignore")
        elif content_type == "application/pdf":
            import pypdf
            reader = pypdf.PdfReader(io.BytesIO(content))
            return "\n".join(page.extract_text() for page in reader.pages)
        elif "wordprocessingml" in content_type:
            from docx import Document
            doc = Document(io.BytesIO(content))
            return "\n".join(p.text for p in doc.paragraphs)
        return ""
