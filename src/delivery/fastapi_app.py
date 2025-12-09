from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel

from src.entities.user import User
from src.use_cases.saving_user.saving_use_case import SavingUseCase
from src.infrastructure.user_repository.in_memory_user_repository import InMemoryUserRepository
from src.presentation.saving_user.presenter import SavingUserPresenter


class CreateUserRequest(BaseModel):
    first_name: str
    last_name: str


class CreateUserResponse(BaseModel):
    user_id: int
    message: str


class AlwaysAuthorizedService:

    def is_authorized(self) -> bool:
        return True


def build_saving_user_use_case() -> SavingUseCase:
    user_repository = InMemoryUserRepository()
    authorization_service = AlwaysAuthorizedService()
    notification_service = None
    return SavingUseCase(
        user_repository=user_repository,
        notification_service=notification_service,
        authorization_service=authorization_service,
    )


app = FastAPI(title="Clean Architecture Example")

presenter = SavingUserPresenter()


@app.post(
    "/users",
    response_model=CreateUserResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_user(request: CreateUserRequest) -> CreateUserResponse:
    use_case = build_saving_user_use_case()
    user = User(first_name=request.first_name, last_name=request.last_name)

    response_dto = use_case.execute(user)

    if response_dto is None:
        _raise_not_authorized()

    return _build_success_response(response_dto)


def _raise_not_authorized() -> None:
    view_model = presenter.present(None)
    raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail=view_model.message,
    )


def _build_success_response(response_dto) -> CreateUserResponse:
    view_model = presenter.present(response_dto)
    return CreateUserResponse(
        user_id=view_model.user_id,
        message=view_model.message,
    )
