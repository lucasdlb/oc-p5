import json
import logging
import sys

from app.config import settings


class JSONFormatter(logging.Formatter):
    """Formatte les logs en JSON pour la prod."""

    # Champs standard de LogRecord à exclure des extra
    STANDARD_FIELDS = {
        "name",
        "msg",
        "args",
        "levelname",
        "levelno",
        "pathname",
        "filename",
        "module",
        "exc_info",
        "exc_text",
        "stack_info",
        "lineno",
        "funcName",
        "created",
        "msecs",
        "relativeCreated",
        "thread",
        "threadName",
        "processName",
        "process",
        "message",
        "taskName",
        "asctime",
    }

    def format(self, record):
        log = {
            "timestamp": self.formatTime(record),
            "level": record.levelname,
            "module": record.name,
            "message": record.getMessage(),
        }

        # Ajoute les champs extra automatiquement
        extra = {
            k: v for k, v in record.__dict__.items() if k not in self.STANDARD_FIELDS
        }
        if extra:
            log.update(extra)

        return json.dumps(log)


class DevFormatter(logging.Formatter):
    def format(self, record):
        base = super().format(record)
        extra = {
            k: v
            for k, v in record.__dict__.items()
            if k not in JSONFormatter.STANDARD_FIELDS
        }
        if extra:
            extra_str = " | " + " ".join(f"{k}={v}" for k, v in extra.items())
            return base + extra_str
        return base


def setup_logging():
    # Silence les loggers tiers verbeux
    logging.getLogger("gradio").setLevel(logging.WARNING)
    logging.getLogger("asyncio").setLevel(logging.WARNING)
    logging.getLogger("httpcore").setLevel(logging.WARNING)
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("urllib3").setLevel(logging.WARNING)

    console_handler = logging.StreamHandler(sys.stdout)
    file_handler = logging.FileHandler("./ui.log", mode="a")

    if settings.debug:
        # Dev → logs lisibles
        formatter = DevFormatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
        level = logging.DEBUG
    else:
        # Prod → logs JSON parsables
        formatter = JSONFormatter()
        level = logging.INFO

    console_handler.setFormatter(formatter)
    file_handler.setFormatter(formatter)

    logging.basicConfig(level=level, handlers=[console_handler, file_handler])
