from fastapi.testclient import TestClient

from src.delivery.fastapi_app import app


client = TestClient(app)


def test_create_user_returns_201_and_view_model_json():
    # Arrange
    payload = {
        "first_name": "Abderrahmane",
        "last_name": "Ben Aicha",
    }

    # Act
    response = client.post("/users", json=payload)

    # Assert
    assert response.status_code == 201

    body = response.json()
    assert "user_id" in body
    assert body["user_id"] == 1

    assert "message" in body
    assert "success" in body["message"].lower()
