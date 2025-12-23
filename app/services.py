from datetime import datetime
from typing import List
from collections import Counter
from app.models import LogEntry, LogStats

TIMESTAMP_FORMAT = "%Y-%m-%d %H:%M:%S"


def parse_datetime(value: str | None) -> datetime | None:
    if not value:
        return None

    try:
        return datetime.strptime(value, TIMESTAMP_FORMAT)
    except ValueError:
        raise ValueError("Invalid timestamp format")


def filter_logs(
    logs: List[LogEntry],
    level: str | None,
    component: str | None,
    start_time: datetime | None,
    end_time: datetime | None,
):
    result = logs

    if level:
        result = [l for l in result if l.level == level]

    if component:
        result = [l for l in result if l.component == component]

    if start_time:
        result = [l for l in result if l.timestamp >= start_time]

    if end_time:
        result = [l for l in result if l.timestamp <= end_time]

    return result


def paginate(items: List, page: int, page_size: int):
    start = (page - 1) * page_size
    end = start + page_size
    return items[start:end]


def calculate_stats(logs: List[LogEntry]) -> LogStats:
    level_counts = Counter(log.level for log in logs)
    component_counts = Counter(log.component for log in logs)

    return LogStats(
        total_logs=len(logs),
        logs_per_level=dict(level_counts),
        logs_per_component=dict(component_counts),
    )
