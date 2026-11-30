from __future__ import annotations

from typing import TYPE_CHECKING, TypeAlias

from FastApi_ratelimiter.storage.memory import MemoryStorage
from FastApi_ratelimiter.storage.redis_backend import RedisStorage
from FastApi_ratelimiter.types1 import StorageType

if TYPE_CHECKING:
    from FastApi_ratelimiter.configuration import StorageSettings


Storage: TypeAlias = MemoryStorage | RedisStorage  # noqa: UP040


def create_storage(settings: StorageSettings) -> Storage:
    """
    Factory function to create appropriate storage backend.
    """
    if settings.REDIS_URL is not None:
        return RedisStorage.from_settings(settings)
    return MemoryStorage.from_settings(settings)


__all__ = [
    "MemoryStorage",
    "RedisStorage",
    "Storage",
    "StorageType",
    "create_storage",
]