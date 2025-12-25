"""Модуль сущности пользователя."""

from dataclasses import dataclass

from lib.domain.value_objects import UserId


@dataclass
class User:
    """Модель пользователя."""

    id: UserId
    name: str
    # email: Email | None
    # roles: set[Role]  # TODO(Aleksandr): Добавить позже  # noqa: FIX002, TD003


__all__ = [
    "User",
]
