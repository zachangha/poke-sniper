"""Shared logging setup: console handler (INFO) + rotating file handler (DEBUG).

Usage:
    from src.logger import get_logger

    logger = get_logger(__name__)
    logger.info("Bot starting up")
    logger.debug("Polling Target SKU 12345678")
"""

from __future__ import annotations

import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
LOG_DIR = PROJECT_ROOT / "logs"
LOG_FILE = LOG_DIR / "bot.log"

FORMATTER = logging.Formatter(
    fmt="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

MAX_BYTES = 5 * 1024 * 1024  # 5 MB per log file
BACKUP_COUNT = 5


def get_logger(name: str) -> logging.Logger:
    """Return a logger configured with a console handler (INFO) and a
    rotating file handler (DEBUG) writing to logs/bot.log.
    """
    logger = logging.getLogger(name)

    if logger.handlers:
        # Already configured (e.g. re-imported); avoid duplicate handlers.
        return logger

    logger.setLevel(logging.DEBUG)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(FORMATTER)
    logger.addHandler(console_handler)

    LOG_DIR.mkdir(parents=True, exist_ok=True)
    file_handler = RotatingFileHandler(
        LOG_FILE, maxBytes=MAX_BYTES, backupCount=BACKUP_COUNT, encoding="utf-8"
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(FORMATTER)
    logger.addHandler(file_handler)

    logger.propagate = False

    return logger
