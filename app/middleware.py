import time
from fastapi import Request
from app.logger import logger

REQUEST_COUNT = 0


async def logging_middleware(request: Request, call_next):
    global REQUEST_COUNT
    REQUEST_COUNT += 1

    start_time = time.perf_counter()
    response = None

    try:
        response = await call_next(request)
        return response
    finally:
        duration_ms = (time.perf_counter() - start_time) * 1000

        logger.info(
            "Request #%d %s %s completed in %.2fms status=%d",
            REQUEST_COUNT,
            request.method,
            request.url.path,
            duration_ms,
            getattr(response, "status_code", 500),
        )
