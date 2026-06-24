"""
Notifications route
"""

from fastapi import APIRouter, HTTPException
import logging

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/notifications")
async def list_notifications():
    """List all notifications"""
    return {"notifications": []}


@router.post("/notifications")
async def create_notification(notification: dict):
    """Create a new notification"""
    return {"id": "notif_1", "status": "sent"}
