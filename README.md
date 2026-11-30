# FastAPI Rate Limiter

An asynchronous rate limiting library for FastAPI and Starlette applications. It tracks request usage by client fingerprint and endpoint, applies configurable limits, and rejects requests over the limit with the standard HTTP **429 Too Many Requests** response.

## Features

- **Several ways to apply limits:** decorate an endpoint, add ASGI middleware, or use FastAPI dependencies.
- **Multiple rules per endpoint:** combine limits such as `10/minute` and `100/hour`.
- **Rate limiting algorithms:** sliding window, fixed window, and token bucket.
- **Storage backends:** in-memory storage for development and Redis storage for shared state across application workers. A memory fallback can be configured.
- **Client identification:** fingerprints can use IP address, user agent, and authentication data, with configurable fingerprint levels and trusted proxy handling.
- **Rate limit headers:** successful and rejected checks include available usage information such as `RateLimit-Limit`, `RateLimit-Remaining`, `RateLimit-Reset`, and `Retry-After`.
- **Middleware controls:** set a default limit, override limits by path, include or exclude paths, and optionally use gradual delay behavior with `SlowDownMiddleware`.
- **Configurable responses:** customize the HTTP 429 message and detail through `HTTP_429_MESSAGE` and `HTTP_429_DETAIL`.

## Install dependencies

This source archive does not include packaging metadata. From the project root, install the runtime dependencies:

```bash
python -m pip install fastapi pydantic-settings redis
```

To run the test suite, install the test dependencies too:

```bash
python -m pip install pytest pytest-asyncio httpx
```

## Quick start with a decorator

```python
from fastapi import FastAPI, Request

from FastApi_ratelimiter.limiter import RateLimiter

app = FastAPI()
limiter = RateLimiter()


@app.get("/items")
@limiter.limit("10/minute", "100/hour")
async def list_items(request: Request):
    return {"items": []}
```

Requests beyond either configured limit receive HTTP 429. The limiter uses in-memory storage by default, which is suitable for local development and single-process use. Configure Redis for shared rate limits across multiple workers or application instances.

## Quick start with middleware

Use middleware when a default limit should apply across routes. You can override selected paths and exclude health endpoints:

```python
from fastapi import FastAPI

from FastApi_ratelimiter.limiter import RateLimiter
from FastApi_ratelimiter.middleware import RateLimitMiddleware

app = FastAPI()
limiter = RateLimiter()

app.add_middleware(
    RateLimitMiddleware,
    limiter=limiter,
    default_limit="100/minute",
    path_limits={"/login": "5/minute"},
    exclude_paths=["/docs"],
)
```

The middleware already excludes `/health`, `/healthz`, `/ready`, and `/metrics`.

## Configuration

Settings are defined in `FastApi_ratelimiter/configuration.py` and can be supplied through `RateLimiterSettings` or environment variables with the `RATELIMIT_` prefix. Nested settings use their own prefixes, including `RATELIMIT_FP_` for fingerprint settings and `RATELIMIT_DEFENSE_` for defense settings. A `.env` file is supported.

For example, the default response configuration is:

```text
HTTP_429_MESSAGE=Too Many Requests
HTTP_429_DETAIL=Rate limit exceeded. Please try again later.
```

Set a Redis URL in configuration to use Redis storage. Keep credentials and other secrets out of source control.

## Run the tests

From the project root:

```bash
python -m pytest testsrlimiter -q
```

## Test results for the HTTP 429 update

- The complete pytest suite passed in the existing project virtual environment (**228 tests**).
- Direct checks confirmed the public status constant and `TooManyRequests` exception both use status code 429.


