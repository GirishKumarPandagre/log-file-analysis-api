from pathlib import Path
from datetime import datetime
from typing import List
from app.models import LogEntry
from app.logger import logger

TIMESTAMP_FORMAT = "%Y-%m-%d %H:%M:%S"


def read_logs(log_dir: str) -> List[LogEntry]:
    logs: list[LogEntry] = []
    log_id = 1
    files_read = 0

    logger.info("Reading log files from directory: %s", log_dir)

    for file in Path(log_dir).glob("*.log"):
        files_read += 1
        logger.info("Reading log file: %s", file.name)

        with open(file, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split("\t")
                if len(parts) != 4:
                    continue

                try:
                    timestamp = datetime.strptime(parts[0], TIMESTAMP_FORMAT)
                except ValueError:
                    continue

                logs.append(
                    LogEntry(
                        id=log_id,
                        timestamp=timestamp,
                        level=parts[1],
                        component=parts[2],
                        message=parts[3],
                    )
                )
                log_id += 1

    logger.info(
        "Finished loading logs. Files=%d, Entries=%d",
        files_read,
        len(logs),
    )

    return logs
