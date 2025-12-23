from datetime import datetime
from pydantic import BaseModel


class LogEntry(BaseModel):
    id: int
    timestamp: datetime
    level: str
    component: str
    message: str


class LogStats(BaseModel):
    total_logs: int
    logs_per_level: dict[str, int]
    logs_per_component: dict[str, int]
