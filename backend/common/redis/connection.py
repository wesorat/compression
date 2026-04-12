from redis import Redis
from backend.common.config import settings
from functools import lru_cache


@lru_cache(maxsize=1)
def get_redis_client() -> Redis:
    return Redis.from_url(settings.REDIS_URL)
