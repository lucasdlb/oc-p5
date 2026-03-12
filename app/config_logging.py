import json
import logging
import sys

from app.config import settings


class JSONFormatter(logging.Formatter):
    """Formatte les logs en JSON pour la prod."""

    def format(self, record):
        log = {
            "timestamp": self.formatTime(record),
            "level": record.levelname,
            "module": record.name,
            "message": record.getMessage(),
        }

        return json.dumps(log)


def setup_logging():
    console_handler = logging.StreamHandler(sys.stdout)
    file_handler = logging.FileHandler("app.log", mode="a")

    if settings.debug:
        # Dev → logs lisibles
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )
        level = logging.DEBUG
    else:
        # Prod → logs JSON parsables
        formatter = JSONFormatter()
        level = logging.INFO

    console_handler.setFormatter(formatter)
    file_handler.setFormatter(formatter)

    logging.basicConfig(level=level, handlers=[console_handler, file_handler])
