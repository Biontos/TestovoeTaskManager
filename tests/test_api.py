from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_and_get_task():
    response = client.post("/tasks/", json={"title": "Test", "description": "Desc"})
    assert response.status_code == 200
    task = response.json()
    task_id = task["id"]

    r = client.get(f"/tasks/{task_id}")
    assert r.status_code == 200
    assert r.json()["title"] == "Test"