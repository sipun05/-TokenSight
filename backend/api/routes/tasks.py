"""
Tasks route
"""

from fastapi import APIRouter, HTTPException
import logging

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/tasks")
async def list_tasks():
    """List all tasks"""
    return {"tasks": []}


@router.get("/tasks/{task_id}")
async def get_task(task_id: str):
    """Get a specific task"""
    return {"id": task_id, "name": "Sample Task", "status": "pending", "progress": 0}
