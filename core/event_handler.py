from __future__ import annotations

import logging
from typing import Any

from utils.logger import get_logger


class EventHandler:
    def __init__(self, bot: Any) -> None:
        self.bot = bot
        self._logger: logging.Logger = get_logger("EventHandler")

    def register(self) -> None:
        self._logger.info("Event handler registered")
