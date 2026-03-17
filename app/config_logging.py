"""Logging configuration for the application."""

import json
import logging
import sys
from typing import Any

from app.config import settings


class JSONFormatter(logging.Formatter):
    """Format logs as JSON for production environments."""

    def format(self, record: logging.LogRecord) -> str:
        """Format a log record as JSON."""
        log: dict[str, Any] = {
            "timestamp": self.formatTime(record),
            "level": record.levelname,
            "module": record.name,
            "message": record.getMessage(),
        }

        return json.dumps(log)


def setup_logging() -> None:
    """Configure application logging based on environment."""
    console_handler = logging.StreamHandler(sys.stdout)
    file_handler = logging.FileHandler("app.log", mode="a")

    if settings.debug:
        formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
        level = logging.DEBUG
    else:
        formatter = JSONFormatter()
        level = logging.INFO

    console_handler.setFormatter(formatter)
    file_handler.setFormatter(formatter)

    logging.basicConfig(level=level, handlers=[console_handler, file_handler])
