from fastapi.testclient import TestClient

import app as app_module


def test_health_endpoint():
    response = TestClient(app_module.app).get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_empty_travel_message_returns_400():
    response = TestClient(app_module.app).post(
        "/api/travel",
        json={"message": "   "},
    )

    assert response.status_code == 400
    assert response.json()["success"] is False


def test_rejection_without_feedback_returns_400():
    response = TestClient(app_module.app).post(
        "/api/travel/approve",
        json={
            "thread_id": "thread-123",
            "approved": False,
            "feedback": "",
        },
    )

    assert response.status_code == 400
    assert "revision feedback" in response.json()["error"]
