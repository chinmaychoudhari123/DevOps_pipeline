import pytest
from app import app as flask_app


@pytest.fixture
def client():
    flask_app.config["TESTING"] = True
    with flask_app.test_client() as client:
        yield client


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    data = response.get_json()
    assert data["message"] == "Hello from the DevOps demo app!"
    assert "hostname" in data


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "healthy"


def test_tasks(client):
    response = client.get("/api/tasks")
    assert response.status_code == 200
    data = response.get_json()
    assert "tasks" in data
    assert len(data["tasks"]) == 2
    assert data["tasks"][0]["title"] == "Set up CI/CD pipeline"
    assert data["tasks"][0]["done"] is True
    assert data["tasks"][1]["done"] is False


def test_metrics_endpoint_exists(client):
    # prometheus_flask_exporter auto-registers /metrics
    response = client.get("/metrics")
    assert response.status_code == 200