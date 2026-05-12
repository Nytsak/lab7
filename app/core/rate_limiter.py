import time
from fastapi import Request, HTTPException
import redis

redis_client = redis.Redis(
    host="redis",  # ВАЖЛИВО для Docker!
    port=6379,
    decode_responses=True
)

RATE_LIMITS = {
    "anonymous": (2, 60),
    "authenticated": (10, 60),
}


async def rate_limit(request: Request, user_id: str | None = None):
    identity = user_id or request.client.host

    limit_type = "authenticated" if user_id else "anonymous"
    limit, period = RATE_LIMITS[limit_type]

    key = f"rate_limit:{identity}"

    now = time.time()
    window_start = now - period

    redis_client.zremrangebyscore(key, 0, window_start)

    request_count = redis_client.zcard(key)

    if request_count >= limit:
        raise HTTPException(status_code=429, detail="Too Many Requests")

    redis_client.zadd(key, {str(now): now})
    redis_client.expire(key, period)