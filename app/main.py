from fastapi import FastAPI, HTTPException, Query
from app.config import LOG_DIRECTORY, DEFAULT_PAGE_SIZE, MAX_PAGE_SIZE
from app.log_reader import read_logs
from app.services import (
    filter_logs,
    paginate,
    calculate_stats,
    parse_datetime,
)
from app.models import LogEntry, LogStats
from app.logger import logger
from app.middleware import logging_middleware

app = FastAPI(title="Log File Analysis API")
app.middleware("http")(logging_middleware)

LOGS = read_logs(LOG_DIRECTORY)
LOG_INDEX = {log.id: log for log in LOGS}

logger.info("Application started. Total logs loaded: %d", len(LOGS))


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "logs_loaded": len(LOGS)
    }


@app.get("/logs", response_model=list[LogEntry])
def get_logs(
    level: str | None = None,
    component: str | None = None,
    start_time: str | None = None,
    end_time: str | None = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(DEFAULT_PAGE_SIZE, ge=1, le=MAX_PAGE_SIZE),
):
    logger.info(
        "GET /logs filters | level=%s component=%s start=%s end=%s page=%d page_size=%d",
        level,
        component,
        start_time,
        end_time,
        page,
        page_size,
    )

    try:
        start_dt = parse_datetime(start_time)
        end_dt = parse_datetime(end_time)
    except ValueError:
        logger.error(
            "Invalid timestamp format | start=%s end=%s",
            start_time,
            end_time,
        )
        raise HTTPException(
            status_code=400,
            detail="Invalid timestamp format. Use YYYY-MM-DD HH:MM:SS",
        )

    filtered = filter_logs(
        LOGS,
        level=level,
        component=component,
        start_time=start_dt,
        end_time=end_dt,
    )

    paged = paginate(filtered, page, page_size)

    logger.info(
        "GET /logs results | total_matched=%d returned=%d",
        len(filtered),
        len(paged),
    )

    return paged


@app.get("/logs/stats", response_model=LogStats)
def get_log_stats():
    logger.info("GET /logs/stats requested")
    return calculate_stats(LOGS)


@app.get("/logs/{log_id}", response_model=LogEntry)
def get_log_by_id(log_id: int):
    logger.info("GET /logs/%d requested", log_id)

    log = LOG_INDEX.get(log_id)
    if not log:
        logger.warning("Log ID not found: %d", log_id)
        raise HTTPException(status_code=404, detail="Log ID not found")

    return log
