"""Тесты для значимого объекта идентификатора пользователя."""

from dataclasses import FrozenInstanceError

import pytest

from lib.domain.value_objects import UserId


@pytest.mark.parametrize("value", [1, 0, -1, 100, -100])
def test_user_id_creation_with_value(value: int) -> None:
    """Тест создания UserId с различными значениями."""
    user_id = UserId(value=value)
    assert user_id.value == value


def test_user_id_is_frozen():
    """Тест, что UserId является неизменяемым объектом."""
    user_id = UserId(value=1)
    with pytest.raises(FrozenInstanceError):
        user_id.value = 2  # pyright: ignore[reportAttributeAccessIssue]


def test_user_id_equality():
    """Тест сравнения двух UserId с одинаковыми значениями."""
    user_id1 = UserId(value=1)
    user_id2 = UserId(value=1)
    assert user_id1 == user_id2


@pytest.mark.parametrize(("value1", "value2"), [(1, 2), (0, 1), (-1, 0), (10, 20)])
def test_user_id_inequality(value1: int, value2: int) -> None:
    """Тест сравнения двух UserId с разными значениями."""
    user_id1 = UserId(value=value1)
    user_id2 = UserId(value=value2)
    assert user_id1 != user_id2
