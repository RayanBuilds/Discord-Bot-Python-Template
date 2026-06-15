from __future__ import annotations

import logging
from typing import Any

from utils.logger import get_logger


class CommandHandler:
    def __init__(self, bot: Any) -> None:
        self.bot = bot
        self._logger: logging.Logger = get_logger("CommandHandler")

    async def sync_commands(self) -> None:
        config = getattr(self.bot, "config", None) or {}
        sync = config.get("sync_commands", True)
        if not sync:
            self._logger.info("Command syncing is disabled in config")
            return

        debug_guilds = config.get("debug_guilds", [])
        try:
            if debug_guilds:
                for guild_id in debug_guilds:
                    guild = self.bot.get_guild(guild_id)
                    if guild:
                        self.bot.tree.copy_global_to(guild=guild)
                        await self.bot.tree.sync(guild=guild)
                        self._logger.info(f"Synced commands to debug guild: {guild.name} ({guild_id})")
            else:
                await self.bot.tree.sync()
                self._logger.info("Synced commands globally")
        except Exception as e:
            self._logger.error(f"Failed to sync commands: {e}", exc_info=True)

    async def setup_prefix_commands(self) -> None:
        config = getattr(self.bot, "config", None) or {}
        prefix = config.get("prefix", "!")

        @self.bot.listen()
        async def on_message(message: Any) -> None:
            if message.author.bot:
                return
            if message.content.startswith(prefix):
                self._logger.debug(
                    f"Prefix command received: {message.content} from {message.author}"
                )
