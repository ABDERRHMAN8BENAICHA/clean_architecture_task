import pytest

from src.use_cases.saving_user.response_dto import SavingUserResponseDTO
from src.presentation.saving_user.presenter import SavingUserPresenter
from src.presentation.saving_user.view_model import SavingUserViewModel


def test_presenter_builds_success_view_model_from_response_dto():
    # Arrange
    response_dto = SavingUserResponseDTO(user_id=42)
    presenter = SavingUserPresenter()

    # Act
    view_model = presenter.present(response_dto)

    # Assert
    assert isinstance(view_model, SavingUserViewModel)
    assert view_model.user_id == 42
    assert "success" in view_model.message.lower()


def test_presenter_builds_not_authorized_view_model_when_response_is_none():
    # Arrange
    presenter = SavingUserPresenter()

    # Act
    view_model = presenter.present(None)

    # Assert
    assert isinstance(view_model, SavingUserViewModel)
    assert view_model.user_id is None
    assert "not authorized" in view_model.message.lower()
