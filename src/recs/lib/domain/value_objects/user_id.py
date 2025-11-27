"""Модуль значимого объекта идентификатора пользователя."""

from dataclasses import dataclass


@dataclass(frozen=True)
class UserId:
    """Уникальный идентификатор пользователя."""

    value: int


__all__ = [
    "UserId",
]
