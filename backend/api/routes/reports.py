"""
Reports route
"""

from fastapi import APIRouter, HTTPException
import logging

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/reports")
async def list_reports():
    """List all reports"""
    return {"reports": []}


@router.get("/reports/{report_id}")
async def get_report(report_id: str):
    """Get a specific report"""
    return {"id": report_id, "title": "Sample Report", "status": "published"}
