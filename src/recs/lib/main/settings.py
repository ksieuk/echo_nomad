"""Настройки проекта"""

import logging
import warnings

import pydantic

import lib.utils.models_utils.settings as settings_utils

logger_ = logging.getLogger(__name__)


class AppSettings(pydantic.BaseModel):
    """Настройки приложения"""

    env: str = "production"
    debug: bool = False

    @property
    def is_development(self) -> bool:
        """Проверка, является ли приложение в режиме разработки"""
        return self.env == "development"

    @property
    def is_debug(self) -> bool:
        """Проверка, является ли приложение в режиме отладки"""
        if not self.is_development and self.debug:
            warnings.warn("APP_DEBUG is True не в режиме разработки!", UserWarning, stacklevel=2)

        return self.debug


class Settings(settings_utils.BaseSettings):
    """Настройки проекта"""

    use_config_yml: bool = True

    app: AppSettings = pydantic.Field(default_factory=AppSettings)

