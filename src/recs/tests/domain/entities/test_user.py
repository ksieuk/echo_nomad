"""Тесты для сущности пользователя."""

from lib.domain.entities.user import User
from lib.domain.value_objects import UserId


def test_user_creation_with_valid_data():
    """Тест создания User с валидными данными."""
    user_id = UserId(value=1)
    user = User(id=user_id, name="John Doe")
    assert user.id == user_id
    assert user.name == "John Doe"


def test_user_equality():
    """Тест сравнения двух User с одинаковыми данными."""
    user_id1 = UserId(value=1)
    user_id2 = UserId(value=1)
    user1 = User(id=user_id1, name="John Doe")
    user2 = User(id=user_id2, name="John Doe")
    assert user1 == user2


def test_user_inequality_different_ids():
    """Тест сравнения двух User с разными ID."""
    user_id1 = UserId(value=1)
    user_id2 = UserId(value=2)
    user1 = User(id=user_id1, name="John Doe")
    user2 = User(id=user_id2, name="John Doe")
    assert user1 != user2


def test_user_inequality_different_names():
    """Тест сравнения двух User с разными именами."""
    user_id = UserId(value=1)
    user1 = User(id=user_id, name="John Doe")
    user2 = User(id=user_id, name="Jane Doe")
    assert user1 != user2


def test_user_with_empty_name():
    """Тест создания User с пустым именем."""
    user_id = UserId(value=1)
    user = User(id=user_id, name="")
    assert user.name == ""


def test_user_name_modification():
    """Тест изменения имени пользователя."""
    user_id = UserId(value=1)
    user = User(id=user_id, name="John Doe")
    user.name = "Jane Doe"
    assert user.name == "Jane Doe"
