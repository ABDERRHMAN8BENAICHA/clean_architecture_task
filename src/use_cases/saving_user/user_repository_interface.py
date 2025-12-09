from abc import ABCMeta, abstractmethod

from src.entities.user import User


class UserRepositoryInterface(metaclass=ABCMeta):
    @abstractmethod
    def save(self, user: User) -> int:
        raise NotImplementedError

    @abstractmethod
    def find_by_id(self, user_id: int) -> User | None:
        raise NotImplementedError
