"""
TokenSight AI - Main FastAPI Application
"""

import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from api.routes import analyze, workflow, documents, reports, tasks, notifications, history
from config import settings

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application lifecycle"""
    # Startup
    logger.info("Starting TokenSight AI backend...")
    logger.info(f"Environment: {settings.ENV}")
    yield
    # Shutdown
    logger.info("Shutting down TokenSight AI backend...")


# Create FastAPI app
app = FastAPI(
    title="TokenSight AI",
    description="Autonomous AI Research and Analysis Platform",
    version="1.0.0",
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "TokenSight AI"}


# Include routers
app.include_router(analyze.router, prefix="/api/v1", tags=["Analysis"])
app.include_router(workflow.router, prefix="/api/v1", tags=["Workflows"])
app.include_router(documents.router, prefix="/api/v1", tags=["Documents"])
app.include_router(reports.router, prefix="/api/v1", tags=["Reports"])
app.include_router(tasks.router, prefix="/api/v1", tags=["Tasks"])
app.include_router(notifications.router, prefix="/api/v1", tags=["Notifications"])
app.include_router(history.router, prefix="/api/v1", tags=["History"])


# Exception handlers
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Global exception handler"""
    logger.error(f"Unhandled exception: {exc}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
