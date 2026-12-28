from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_workflow_requires_approval_by_default():
    response = client.post("/api/automation/run", json={
        "input_text": "  Hello   world  ",
        "steps": ["trim_whitespace", "collapse_whitespace"],
    })
    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "awaiting_approval"
    assert payload["output"] == "Hello world"


def test_approved_workflow_completes():
    response = client.post("/api/automation/run", json={
        "input_text": "Hello world",
        "steps": ["uppercase"],
        "approval_required": True,
        "approved": True,
    })
    assert response.status_code == 200
    assert response.json()["status"] == "completed"
    assert response.json()["output"] == "HELLO WORLD"


def test_rejects_too_many_steps():
    response = client.post("/api/automation/run", json={
        "input_text": "Hello",
        "steps": ["trim_whitespace"] * 9,
    })
    assert response.status_code == 422



def test_rejects_unsupported_workflow_action():
    response = client.post("/api/automation/run", json={
        "input_text": "Hello",
        "steps": ["run_shell_command"],
    })
    assert response.status_code == 422


def test_rejects_empty_workflow_input_and_steps():
    empty_input = client.post("/api/automation/run", json={
        "input_text": " ",
        "steps": ["uppercase"],
    })
    empty_steps = client.post("/api/automation/run", json={
        "input_text": "Hello",
        "steps": [],
    })
    assert empty_input.status_code == 422
    assert empty_steps.status_code == 422


def test_explicitly_disabled_approval_completes_allowlisted_workflow():
    response = client.post("/api/automation/run", json={
        "input_text": "Hello",
        "steps": ["uppercase"],
        "approval_required": False,
    })
    assert response.status_code == 200
    assert response.json()["status"] == "completed"
    assert response.json()["approval_required"] is False
    assert response.json()["output"] == "HELLO"
