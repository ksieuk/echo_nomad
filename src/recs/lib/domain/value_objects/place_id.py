"""Модуль значимого объекта идентификатора места."""

from dataclasses import dataclass


@dataclass(frozen=True)
class PlaceId:
    """Уникальный идентификатор места."""

    value: int


__all__ = [
    "PlaceId",
]
