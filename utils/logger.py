import logging
import os
from logging.handlers import RotatingFileHandler
from typing import Optional

from rich.console import Console
from rich.logging import RichHandler

_LOG_DIR = "logs"
_LOG_FILE = os.path.join(_LOG_DIR, "bot.log")
_LOG_LEVEL = logging.DEBUG

_console = Console(markup=True, highlight=False)

LEVEL_TO_NAME: dict[int, str] = {
    logging.DEBUG: "DEBUG",
    logging.INFO: "INFO",
    logging.WARNING: "WARNING",
    logging.ERROR: "ERROR",
    logging.CRITICAL: "CRITICAL",
}

_SUCCESS_LEVEL = 25
logging.addLevelName(_SUCCESS_LEVEL, "SUCCESS")

_initialized = False


class CustomRichHandler(RichHandler):
    def emit(self, record: logging.LogRecord) -> None:
        if record.levelno == _SUCCESS_LEVEL:
            record.levelname = "SUCCESS"
        super().emit(record)


def _ensure_log_dir() -> None:
    os.makedirs(_LOG_DIR, exist_ok=True)


def _setup_root_logger() -> None:
    global _initialized
    if _initialized:
        return
    _ensure_log_dir()

    root_logger = logging.getLogger()
    root_logger.setLevel(_LOG_LEVEL)

    console_handler = CustomRichHandler(
        console=_console,
        show_time=True,
        show_path=False,
        markup=True,
        rich_tracebacks=True,
    )
    console_handler.setLevel(_LOG_LEVEL)
    root_logger.addHandler(console_handler)

    file_handler = RotatingFileHandler(
        _LOG_FILE,
        maxBytes=10 * 1024 * 1024,
        backupCount=5,
        encoding="utf-8",
    )
    file_formatter = logging.Formatter(
        "[%(asctime)s] [%(levelname)s] [%(name)s] %(message)s",
        datefmt="%H:%M:%S",
    )
    file_handler.setFormatter(file_formatter)
    file_handler.setLevel(_LOG_LEVEL)
    root_logger.addHandler(file_handler)

    _initialized = True


def get_logger(name: str) -> logging.Logger:
    _setup_root_logger()
    return logging.getLogger(name)


def success_log(logger: logging.Logger, message: str, *args: object, **kwargs: object) -> None:
    logger.log(_SUCCESS_LEVEL, message, *args, **kwargs)
