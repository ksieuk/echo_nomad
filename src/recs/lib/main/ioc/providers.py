"""Провайдеры для контейнера зависимостей."""

from dishka import (
    Provider,
    Scope,
    provide,  # pyright: ignore[reportUnknownVariableType]
)

from lib.main.settings import Settings


class SettingsProvider(Provider):
    """Провайдер для настроек приложения."""

    @provide(scope=Scope.APP)
    async def get_settings(self) -> Settings:
        """
        Создает и возвращает настройки приложения.

        :return: Экземпляр настроек приложения
        """
        return Settings()


__all__ = [
    "SettingsProvider",
]
