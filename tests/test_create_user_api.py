from fastapi.testclient import TestClient

from src.delivery.fastapi_app import app
from src.delivery import fastapi_app as fastapi_module
from src.infrastructure.user_repository.in_memory_user_repository import InMemoryUserRepository
from src.use_cases.saving_user.saving_use_case import SavingUseCase

client = TestClient(app)


def test_create_user_returns_201_and_view_model_json():
    # Arrange
    payload = {
        "first_name": "Islam",
        "last_name": "Hala",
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


def test_create_user_returns_403_when_not_authorized(monkeypatch):
    # Arrange

    def build_unauthorized_use_case() -> SavingUseCase:
        repo = InMemoryUserRepository()

        class UnauthorizedService:
            def is_authorized(self) -> bool:
                return False

        return SavingUseCase(
            user_repository=repo,
            notification_service=None,
            authorization_service=UnauthorizedService(),
        )

    monkeypatch.setattr(
        fastapi_module,
        "build_saving_user_use_case",
        build_unauthorized_use_case,
    )

    payload = {
        "first_name": "Aya",
        "last_name": "Maeouch",
    }

    # Act
    response = client.post("/users", json=payload)

    # Assert
    assert response.status_code == 403

    body = response.json()
    assert "detail" in body
    assert "not authorized" in body["detail"].lower()
