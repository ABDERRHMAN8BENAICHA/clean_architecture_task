from typing import Protocol, Optional

from src.entities.user import User
from src.use_cases.saving_user.user_repository_interface import UserRepositoryInterface
from src.use_cases.saving_user.response_dto import SavingUserResponseDTO


class AuthorizationService(Protocol):
    def is_authorized(self) -> bool:
        ...


class SavingUseCase:
    def __init__(
        self,
        user_repository: UserRepositoryInterface,
        notification_service,
        authorization_service: AuthorizationService,
    ) -> None:
        self.user_repository = user_repository
        self.notification_service = notification_service
        self.authorization_service = authorization_service

    def execute(self, user: User) -> Optional[SavingUserResponseDTO]:
        """
        Execute the use case of saving a user if authorized.

        Returns:
            SavingUserResponseDTO when saving is performed,
            otherwise None (when not authorized).
        """
        if not self._can_save_user():
            return None

        user_id = self.user_repository.save(user)
        return SavingUserResponseDTO(user_id=user_id)

    def _can_save_user(self) -> bool:
        """Business rule deciding whether saving is allowed."""
        return self.authorization_service.is_authorized()
