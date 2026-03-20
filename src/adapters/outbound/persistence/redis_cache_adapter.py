import json
from typing import Any, Optional
import redis
from src.infrastructure.config import Settings

class RedisCacheAdapter:
    """Adapter for caching predictions using Redis."""
    
    def __init__(self, settings: Settings):
        self.client = redis.Redis(
            host=settings.redis_host,
            port=settings.redis_port,
            db=settings.redis_db,
            decode_responses=True
        )
        self.ttl = settings.cache_ttl_seconds

    def get(self, key: str) -> Optional[Any]:
        try:
            data = self.client.get(key)
            if data:
                return json.loads(data)
        except (redis.RedisError, json.JSONDecodeError):
            return None
        return None

    def set(self, key: str, value: Any) -> bool:
        try:
            return self.client.set(key, json.dumps(value), ex=self.ttl)
        except redis.RedisError:
            return False

    def delete(self, key: str) -> bool:
        try:
            return bool(self.client.delete(key))
        except redis.RedisError:
            return False
