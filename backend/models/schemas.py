"""
Pydantic schemas for API requests/responses
"""

from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime


class AnalyzeRequest(BaseModel):
    """Request for analysis"""
    query: str
    project_id: Optional[str] = None
    include_web_search: bool = True
    include_documents: bool = True


class AnalyzeResponse(BaseModel):
    """Response from analysis"""
    task_id: str
    status: str
    progress: int


class WorkflowCreate(BaseModel):
    """Create workflow"""
    name: str
    description: str
    trigger: str
    schedule: Optional[str] = None
    actions: List[Dict[str, Any]]


class WorkflowResponse(BaseModel):
    """Workflow response"""
    id: str
    name: str
    description: str
    enabled: bool


class DocumentUpload(BaseModel):
    """Document upload"""
    title: str
    content: str
    source: str


class ReportResponse(BaseModel):
    """Report response"""
    id: str
    title: str
    status: str
    created_at: datetime


class TaskResponse(BaseModel):
    """Task response"""
    id: str
    name: str
    status: str
    progress: int
    created_at: datetime


class NotificationResponse(BaseModel):
    """Notification response"""
    id: str
    channel: str
    content: str
    read: bool
    created_at: datetime
