"""
Documents route
"""

from fastapi import APIRouter, HTTPException, UploadFile, File
from models.schemas import DocumentUpload
import uuid
import logging

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)):
    """Upload a document"""
    try:
        doc_id = str(uuid.uuid4())
        logger.info(f"Uploaded document: {doc_id}")
        
        return {"id": doc_id, "filename": file.filename, "status": "uploaded"}
    except Exception as e:
        logger.error(f"Error uploading document: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/documents")
async def list_documents():
    """List all documents"""
    return {"documents": []}
