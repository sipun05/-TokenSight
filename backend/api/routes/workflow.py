"""
Workflow route
"""

from fastapi import APIRouter, HTTPException
from models.schemas import WorkflowCreate, WorkflowResponse
import uuid
import logging

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/workflow/create", response_model=WorkflowResponse)
async def create_workflow(workflow: WorkflowCreate):
    """Create a new workflow"""
    try:
        workflow_id = str(uuid.uuid4())
        logger.info(f"Created workflow: {workflow_id}")
        
        return WorkflowResponse(
            id=workflow_id,
            name=workflow.name,
            description=workflow.description,
            enabled=True
        )
    except Exception as e:
        logger.error(f"Error creating workflow: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/workflows")
async def list_workflows():
    """List all workflows"""
    return {"workflows": []}
