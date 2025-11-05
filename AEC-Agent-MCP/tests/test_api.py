from fastapi.testclient import TestClient
from app.main import app
from app.config import settings

client = TestClient(app)


def test_health_check():
    """
    Test the health check endpoint.
    """
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_query_relationships_unauthorized():
    """
    Test the /query/relationships endpoint with no API key.
    """
    response = client.post("/query/relationships", json={"query": "test"})
    assert response.status_code == 403


def test_query_relationships_invalid_key():
    """
    Test the /query/relationships endpoint with an invalid API key.
    """
    response = client.post(
        "/query/relationships",
        json={"query": "test"},
        headers={"X-API-Key": "invalid_key"},
    )
    assert response.status_code == 403


def test_query_drawing_visuals_unauthorized():
    """
    Test the /query/drawing-visuals endpoint with no API key.
    """
    response = client.post("/query/drawing-visuals", json={"query": "test"})
    assert response.status_code == 403


def test_query_drawing_visuals_invalid_key():
    """
    Test the /query/drawing-visuals endpoint with an invalid API key.
    """
    response = client.post(
        "/query/drawing-visuals",
        json={"query": "test"},
        headers={"X-API-Key": "invalid_key"},
    )
    assert response.status_code == 403
