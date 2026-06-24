"""
History route
"""

from fastapi import APIRouter, HTTPException
import logging

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/history")
async def get_history():
    """Get user history"""
    return {"history": []}
