from typing import Optional

from src.use_cases.saving_user.response_dto import SavingUserResponseDTO
from src.presentation.saving_user.view_model import SavingUserViewModel


class SavingUserPresenter:
    def present(self, response_dto: Optional[SavingUserResponseDTO]) -> SavingUserViewModel:
        if response_dto is None:
            return SavingUserViewModel(
                user_id=None,
                message="User is not authorized to be saved.",
            )

        return SavingUserViewModel(
            user_id=response_dto.user_id,
            message=f"User {response_dto.user_id} saved successfully.",
        )