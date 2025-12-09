import pytest

from src.entities.user import User
from src.infrastructure.user_repository.in_memory_user_repository import InMemoryUserRepository


def test_in_memory_repository_saves_and_finds_user_by_id():
    # Arrange
    repo = InMemoryUserRepository()
    user = User("Islam", "Hala")

    # Act
    user_id = repo.save(user)
    retrieved_user = repo.find_by_id(user_id)

    # Assert
    assert user_id == 1
    assert retrieved_user == user
    assert retrieved_user is not user


def test_in_memory_repository_generates_incremental_ids_for_multiple_users():
    # Arrange
    repo = InMemoryUserRepository()
    user1 = User("ali", "ali")
    user2 = User("mani", "mani")

    # Act
    user1_id = repo.save(user1)
    user2_id = repo.save(user2)

    # Assert
    assert user1_id == 1
    assert user2_id == 2
    assert repo.find_by_id(user1_id) == user1
    assert repo.find_by_id(user2_id) == user2
