import pytest
from fastapi import HTTPException
from unittest.mock import patch

from app.core.rate_limiter import rate_limit


class FakeClient:
    host = "127.0.0.1"


class FakeRequest:
    client = FakeClient()


@pytest.mark.asyncio
@patch("app.core.rate_limiter.redis_client")
async def test_anonymous_ok(mock_redis):
    mock_redis.zcard.return_value = 1

    request = FakeRequest()

    await rate_limit(request, None)


@pytest.mark.asyncio
@patch("app.core.rate_limiter.redis_client")
async def test_anonymous_limit(mock_redis):
    mock_redis.zcard.return_value = 2

    request = FakeRequest()

    with pytest.raises(HTTPException) as exc:
        await rate_limit(request, None)

    assert exc.value.status_code == 429


@pytest.mark.asyncio
@patch("app.core.rate_limiter.redis_client")
async def test_auth_ok(mock_redis):
    mock_redis.zcard.return_value = 5

    request = FakeRequest()

    await rate_limit(request, "user123")


@pytest.mark.asyncio
@patch("app.core.rate_limiter.redis_client")
async def test_auth_limit(mock_redis):
    mock_redis.zcard.return_value = 10

    request = FakeRequest()

    with pytest.raises(HTTPException) as exc:
        await rate_limit(request, "user123")

    assert exc.value.status_code == 429