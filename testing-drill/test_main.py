
import pytest
from fastapi.testclient import TestClient

from main import app


# 1. Prepare controlled test data
@pytest.fixture
def patient_db(monkeypatch):

    db = {
        "1": {
            "id": 1,
            "name": "Akshat",
            "age": 21,
            "condition": "Healthy"
        }
    }

    def mock_load_data():
        return db.copy()

    def mock_save_data(data):
        db.clear()
        db.update(data)

    monkeypatch.setattr("main.load_data", mock_load_data)
    monkeypatch.setattr("main.save_data", mock_save_data)

    return db


# 2. Create TestClient
@pytest.fixture
def client(patient_db):

    with TestClient(app) as client:
        yield client


# 3. Test fetching an existing patient
def test_fetch_existing_patient(client):

    response = client.get("/patients/1")

    assert response.status_code == 200

    assert response.json() == {
        "id": 1,
        "name": "Akshat",
        "age": 21,
        "condition": "Healthy"
    }


# 4. Test fetching a nonexistent patient
def test_fetch_nonexistent_patient(client):

    response = client.get("/patients/999")

    assert response.status_code == 404

    assert response.json() == {
        "detail": "Patient doesn't exist"
    }


# 5. Test creating a new patient
def test_create_patient(client):

    response = client.post(
        "/patients",
        json={
            "id": 2,
            "name": "Rahul",
            "age": 22,
            "condition": "Healthy"
        }
    )

    assert response.status_code == 201

    assert response.json() == {
        "message": "Patient created successfully"
    }

    # Verify that the patient was actually stored
    fetch_response = client.get("/patients/2")

    assert fetch_response.status_code == 200

    assert fetch_response.json()["name"] == "Rahul"


# 6. Test creating a duplicate patient
def test_create_duplicate_patient(client):

    response = client.post(
        "/patients",
        json={
            "id": 1,
            "name": "Duplicate",
            "age": 25,
            "condition": "Healthy"
        }
    )

    assert response.status_code == 409

    assert response.json() == {
        "detail": "Patient already exists"
    }


# 7. Test Pydantic validation
def test_create_patient_invalid_age(client):

    response = client.post(
        "/patients",
        json={
            "id": 3,
            "name": "Rohan",
            "age": 16,
            "condition": "Healthy"
        }
    )

    assert response.status_code == 422
