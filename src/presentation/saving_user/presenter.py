from typing import Optional

from src.use_cases.saving_user.response_dto import SavingUserResponseDTO
from src.presentation.saving_user.view_model import SavingUserViewModel


_SUCCESS_TEMPLATE = "User {user_id} saved successfully."
_NOT_AUTHORIZED_MESSAGE = "User is not authorized to be saved."


class SavingUserPresenter:

    def present(self, response_dto: Optional[SavingUserResponseDTO]) -> SavingUserViewModel:
        if response_dto is None:
            return self._build_not_authorized_view_model()

        return self._build_success_view_model(response_dto)

    @staticmethod
    def _build_success_view_model(response_dto: SavingUserResponseDTO) -> SavingUserViewModel:
        return SavingUserViewModel(
            user_id=response_dto.user_id,
            message=_SUCCESS_TEMPLATE.format(user_id=response_dto.user_id),
        )

    @staticmethod
    def _build_not_authorized_view_model() -> SavingUserViewModel:
        return SavingUserViewModel(
            user_id=None,
            message=_NOT_AUTHORIZED_MESSAGE,
        )
