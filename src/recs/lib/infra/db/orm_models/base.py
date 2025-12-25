"""
Базовые определения для ORM моделей
"""

from sqlalchemy import MetaData
from sqlalchemy.orm import registry

metadata = MetaData(schema="app")
mapper_registry = registry()
