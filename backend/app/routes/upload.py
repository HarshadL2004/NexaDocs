import uuid
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.models import UploadResponse
from app.services.embedder import DocumentEmbedder

router = APIRouter()
embedder = DocumentEmbedder()


@router.post("/", response_model=UploadResponse)
async def upload_document(file: UploadFile = File(...)):
    allowed_types = {"application/pdf", "text/plain",
                     "application/vnd.openxmlformats-officedocument.wordprocessingml.document"}
    if file.content_type not in allowed_types:
        raise HTTPException(status_code=400, detail="Unsupported file type. Use PDF, DOCX, or TXT.")

    content = await file.read()
    file_id = str(uuid.uuid4())
    try:
        chunks = await embedder.embed_document(file_id, file.filename, content, file.content_type)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Could not index document: {exc}") from exc

    return UploadResponse(
        file_id=file_id,
        filename=file.filename,
        chunks_indexed=chunks,
        message=f"Successfully indexed {chunks} chunks from {file.filename}",
    )
