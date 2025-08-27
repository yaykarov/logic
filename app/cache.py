from redis import asyncio as aioredis


class RedisCache:
    def __init__(self):
        self.redis = None

    async def init(self):
        self.redis = await aioredis.from_url(
            f"redis://redis:6379",
            decode_responses=True,
            max_connections=10,
        )

    async def get(self, key):
        return await self.redis.get(key)

    async def set(self, key, value):
        await self.redis.set(key, value)


redis_cache = RedisCache()
