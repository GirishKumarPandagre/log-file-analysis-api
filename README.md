# Log File Data Access and Analysis API

## Overview

A REST API built using FastAPI to parse, query, and analyze log files.

## Assumptions

1. Log files are text files with `.log` extension.
2. All logs follow a tab-separated format.
3. Timestamps are in `YYYY-MM-DD HH:MM:SS` format.
4. Logs are loaded into memory at startup.
5. No authentication is required.
6. Pagination is supported.

# For production design considerations, see README_PRODUCTION.md.

## How to Run

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```
