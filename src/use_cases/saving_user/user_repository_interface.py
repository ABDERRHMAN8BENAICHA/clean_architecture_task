from abc import ABCMeta, abstractmethod

from src.entities.user import User


class UserRepositoryInterface(metaclass=ABCMeta):
    @abstractmethod
    def save(self, user: User) -> int:
        raise NotImplementedError
