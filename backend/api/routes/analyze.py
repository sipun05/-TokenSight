"""
Analyze route — triggers the full agent workflow and returns token analytics.
"""

import uuid
import logging
from fastapi import APIRouter, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import Optional, Dict, Any

from workflows.orchestrator import LangGraphOrchestrator
from token_tracker import token_tracker

logger = logging.getLogger(__name__)
router = APIRouter()

# In-memory task store (replace with Redis/DB in production)
_task_store: Dict[str, Dict[str, Any]] = {}


class AnalyzeRequest(BaseModel):
    query: str
    project_id: Optional[str] = None
    model_preference: Optional[str] = "efficient"  # "budget" | "efficient" | "premium"
    include_web_search: bool = True
    include_documents: bool = True


class AnalyzeResponse(BaseModel):
    task_id: str
    session_id: str
    status: str
    message: str


async def _run_workflow(task_id: str, session_id: str, query: str):
    """Background task that runs the full agent pipeline."""
    try:
        _task_store[task_id] = {"status": "running", "progress": 0, "session_id": session_id}
        orchestrator = LangGraphOrchestrator()
        result = await orchestrator.execute_workflow(query=query, session_id=session_id)
        _task_store[task_id] = {
            "status": "completed",
            "progress": 100,
            "session_id": session_id,
            "result": result,
        }
        logger.info(f"Task {task_id} completed | session={session_id}")
    except Exception as e:
        logger.error(f"Task {task_id} failed: {e}", exc_info=True)
        _task_store[task_id] = {
            "status": "failed",
            "progress": 0,
            "session_id": session_id,
            "error": str(e),
        }


@router.post("/analyze", response_model=AnalyzeResponse)
async def analyze(request: AnalyzeRequest, background_tasks: BackgroundTasks):
    """
    Start an analysis workflow.
    Returns immediately with a task_id. Poll GET /analyze/{task_id} for results.
    """
    task_id = str(uuid.uuid4())
    session_id = str(uuid.uuid4())

    logger.info(f"Starting analysis | task={task_id} | query={request.query[:60]}")
    _task_store[task_id] = {"status": "pending", "progress": 0, "session_id": session_id}

    background_tasks.add_task(_run_workflow, task_id, session_id, request.query)

    return AnalyzeResponse(
        task_id=task_id,
        session_id=session_id,
        status="pending",
        message="Analysis started. Use GET /analyze/{task_id} to check progress.",
    )


@router.get("/analyze/{task_id}")
async def get_analysis_result(task_id: str):
    """
    Poll analysis status and get results including full token analytics.
    """
    task = _task_store.get(task_id)
    if not task:
        raise HTTPException(status_code=404, detail=f"Task '{task_id}' not found")
    return task


@router.post("/analyze/sync")
async def analyze_sync(request: AnalyzeRequest):
    """
    Synchronous analysis — runs the full workflow and returns immediately.
    Use for quick queries; use async /analyze for production.
    """
    session_id = str(uuid.uuid4())
    logger.info(f"Sync analysis | session={session_id} | query={request.query[:60]}")

    orchestrator = LangGraphOrchestrator()
    result = await orchestrator.execute_workflow(query=request.query, session_id=session_id)
    return result
