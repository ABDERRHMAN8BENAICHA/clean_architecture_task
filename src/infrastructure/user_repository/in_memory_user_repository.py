from src.entities.user import User
from src.use_cases.saving_user.user_repository_interface import UserRepositoryInterface


class InMemoryUserRepository(UserRepositoryInterface):

    def __init__(self) -> None:
        self._storage: dict[int, User] = {}
        self._next_id: int = 1

    def save(self, user: User) -> int:
        user_id = self._generate_next_id()
        self._storage[user_id] = User(user.first_name, user.last_name)
        return user_id

    def find_by_id(self, user_id: int) -> User | None:
        return self._storage.get(user_id)

    def _generate_next_id(self) -> int:
        current_id = self._next_id
        self._next_id += 1
        return current_id
