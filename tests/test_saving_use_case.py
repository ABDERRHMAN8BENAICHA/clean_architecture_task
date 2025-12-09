from unittest.mock import Mock

import pytest

from src.entities.user import User
from src.use_cases.saving_user.saving_use_case import SavingUseCase
from src.use_cases.saving_user.user_repository_interface import UserRepositoryInterface


@pytest.mark.parametrize("user", [
    User("Islam", "Hala"),
    User("Abd Errahman", "Ben Aicha"),
])
def test_saving_user_saves_the_user_when_authorized(user):
    # Arrange
    spy_user_repository = Mock(spec=UserRepositoryInterface)
    spy_user_repository.save = Mock()

    dummy_notification_service = Mock()
    stub_authorization_service = Mock()
    stub_authorization_service.is_authorized = Mock(return_value=True)

    saving_use_case = SavingUseCase(
        user_repository=spy_user_repository,
        notification_service=dummy_notification_service,
        authorization_service=stub_authorization_service,
    )

    # Act
    saving_use_case.execute(user)

    # Assert
    spy_user_repository.save.assert_called_once_with(user)


@pytest.mark.parametrize("user", [
    User("Islam", "Hala"),
    User("Abd Errahman", "Ben Aicha"),
])
def test_saving_user_is_not_saving_when_not_authorized(user):
    # Arrange
    spy_user_repository = Mock(spec=UserRepositoryInterface)
    spy_user_repository.save = Mock()

    dummy_notification_service = Mock()
    stub_authorization_service = Mock()
    stub_authorization_service.is_authorized = Mock(return_value=False)

    saving_use_case = SavingUseCase(
        user_repository=spy_user_repository,
        notification_service=dummy_notification_service,
        authorization_service=stub_authorization_service,
    )

    # Act
    saving_use_case.execute(user)

    # Assert
    spy_user_repository.save.assert_not_called()
