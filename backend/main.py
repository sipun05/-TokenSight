"""
TokenSight AI - Main FastAPI Application
"""

import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from api.routes import analyze, workflow, documents, reports, tasks, notifications, history
from api.routes import token_analytics
from config import settings

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info(f"Starting TokenSight AI | env={settings.ENV}")
    yield
    logger.info("Shutting down TokenSight AI")


app = FastAPI(
    title="TokenSight AI",
    description=(
        "Autonomous AI Research & Analysis Platform with real-time "
        "token tracking, cost analytics, and model efficiency recommendations."
    ),
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "TokenSight AI",
        "version": "1.0.0",
    }


# Core API routes
app.include_router(analyze.router, prefix="/api/v1", tags=["Analysis"])
app.include_router(token_analytics.router, prefix="/api/v1", tags=["Token Analytics"])
app.include_router(workflow.router, prefix="/api/v1", tags=["Workflows"])
app.include_router(documents.router, prefix="/api/v1", tags=["Documents"])
app.include_router(reports.router, prefix="/api/v1", tags=["Reports"])
app.include_router(tasks.router, prefix="/api/v1", tags=["Tasks"])
app.include_router(notifications.router, prefix="/api/v1", tags=["Notifications"])
app.include_router(history.router, prefix="/api/v1", tags=["History"])


@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    return JSONResponse(status_code=500, content={"detail": "Internal server error"})


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=settings.HOST, port=settings.PORT, reload=settings.DEBUG)
