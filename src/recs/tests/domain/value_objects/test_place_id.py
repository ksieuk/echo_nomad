"""Тесты для значимого объекта идентификатора места."""

from dataclasses import FrozenInstanceError

import pytest

from lib.domain.value_objects import PlaceId


@pytest.mark.parametrize("value", [1, 0, -1, 100, -100])
def test_place_id_creation_with_value(value: int) -> None:
    """Тест создания PlaceId с различными значениями."""
    place_id = PlaceId(value=value)
    assert place_id.value == value


def test_place_id_is_frozen():
    """Тест, что PlaceId является неизменяемым объектом."""
    place_id = PlaceId(value=1)
    with pytest.raises(FrozenInstanceError):
        place_id.value = 2  # pyright: ignore[reportAttributeAccessIssue]


def test_place_id_equality():
    """Тест сравнения двух PlaceId с одинаковыми значениями."""
    place_id1 = PlaceId(value=1)
    place_id2 = PlaceId(value=1)
    assert place_id1 == place_id2


@pytest.mark.parametrize(("value1", "value2"), [(1, 2), (0, 1), (-1, 0), (10, 20)])
def test_place_id_inequality(value1: int, value2: int) -> None:
    """Тест сравнения двух PlaceId с разными значениями."""
    place_id1 = PlaceId(value=value1)
    place_id2 = PlaceId(value=value2)
    assert place_id1 != place_id2
