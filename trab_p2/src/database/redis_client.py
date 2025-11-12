from redis.asyncio import Redis
import os


REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379")
redis = Redis.from_url(REDIS_URL, decode_responses=True)


async def get_saldo(motorista: str) -> float:
key = f"saldo:{motorista.lower()}"
val = await redis.get(key)
return float(val) if val is not None else 0.0


async def incr_saldo(motorista: str, amount: float) -> float:
key = f"saldo:{motorista.lower()}"
# INCRBYFLOAT é atômico
return await redis.incrbyfloat(key, amount)