"""
Tests for TokenSight AI Backend
"""

import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health_check():
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


@pytest.mark.asyncio
async def test_analyze_endpoint():
    """Test analyze endpoint"""
    response = client.post("/api/v1/analyze", json={"query": "Test query"})
    assert response.status_code == 200
    assert "task_id" in response.json()


@pytest.mark.asyncio
async def test_list_reports():
    """Test list reports endpoint"""
    response = client.get("/api/v1/reports")
    assert response.status_code == 200
    assert "reports" in response.json()


@pytest.mark.asyncio
async def test_list_tasks():
    """Test list tasks endpoint"""
    response = client.get("/api/v1/tasks")
    assert response.status_code == 200
    assert "tasks" in response.json()


def test_create_workflow():
    """Test create workflow endpoint"""
    workflow_data = {
        "name": "Test Workflow",
        "description": "A test workflow",
        "trigger": "schedule",
        "schedule": "0 8 * * *",
        "actions": [{"type": "analyze", "query": "test"}]
    }
    response = client.post("/api/v1/workflow/create", json=workflow_data)
    assert response.status_code == 200
    assert "id" in response.json()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
