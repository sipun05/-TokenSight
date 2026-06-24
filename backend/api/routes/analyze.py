"""
Analyze route
"""

from fastapi import APIRouter, Depends, HTTPException
from models.schemas import AnalyzeRequest, AnalyzeResponse
from agents.planner.agent import PlannerAgent
import uuid
import logging

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/analyze", response_model=AnalyzeResponse)
async def analyze(request: AnalyzeRequest):
    """
    Analyze query using the AI agent system
    """
    try:
        task_id = str(uuid.uuid4())
        
        # Initialize planner agent
        planner = PlannerAgent()
        
        # Decompose the task
        plan = await planner.plan(request.query)
        
        logger.info(f"Created analysis task {task_id} with plan: {plan}")
        
        return AnalyzeResponse(
            task_id=task_id,
            status="pending",
            progress=0
        )
    except Exception as e:
        logger.error(f"Error in analyze endpoint: {e}")
        raise HTTPException(status_code=500, detail=str(e))
