from typing import Protocol

from src.entities.user import User
from src.use_cases.saving_user.user_repository_interface import UserRepositoryInterface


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

    def execute(self, user: User) -> None:
        """Execute the use case of saving a user if authorized."""
        if not self._can_save_user():
            return

        self.user_repository.save(user)

    def _can_save_user(self) -> bool:
        """Business rule deciding whether saving is allowed."""
        return self.authorization_service.is_authorized()
