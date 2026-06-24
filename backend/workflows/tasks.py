"""
Celery task definitions
"""

from celery import Celery
from config import settings

celery_app = Celery('tokensight')
celery_app.conf.broker_url = settings.CELERY_BROKER_URL
celery_app.conf.result_backend = settings.CELERY_RESULT_BACKEND
celery_app.conf.task_serializer = 'json'
celery_app.conf.accept_content = ['json']
celery_app.conf.result_serializer = 'json'


@celery_app.task
def run_analysis(query: str, task_id: str):
    """Background task to run analysis"""
    from workflows.orchestrator import LangGraphOrchestrator
    import asyncio
    
    orchestrator = LangGraphOrchestrator()
    result = asyncio.run(orchestrator.execute_workflow(query))
    return result


@celery_app.task
def process_document(document_id: str):
    """Background task to process documents"""
    from rag.ingestion.pipeline import DataIngestionPipeline
    import asyncio
    
    pipeline = DataIngestionPipeline()
    # Process document logic here
    return {"document_id": document_id, "status": "processed"}


@celery_app.task
def send_notification(notification_id: str):
    """Background task to send notifications"""
    return {"notification_id": notification_id, "status": "sent"}
