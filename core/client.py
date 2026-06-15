from __future__ import annotations

import logging
from typing import Any, Optional

import discord
from discord.ext import commands

from utils.config import ConfigLoader
from utils.database import DBManager
from utils.logger import get_logger, success_log

from .addon_loader import AddonLoader
from .command_handler import CommandHandler
from .error_handler import ErrorHandler
from .event_handler import EventHandler


class BotClient(commands.Bot):
    def __init__(self) -> None:
        intents = discord.Intents.default()
        intents.message_content = True
        intents.members = True
        intents.guilds = True

        super().__init__(
            command_prefix=self._get_prefix,
            intents=intents,
            help_command=None,
        )

        self.config: dict[str, Any] = {}
        self.emojis_config: dict[str, Any] = {}
        self.colors: dict[str, Any] = {}
        self.logger: Optional[logging.Logger] = None
        self.db: Optional[DBManager] = None
        self.addons_loaded: list[dict[str, Any]] = []
        self.cooldown_manager: Optional[Any] = None

        self._config_loader: Optional[ConfigLoader] = None
        self._addon_loader: Optional[AddonLoader] = None
        self._command_handler: Optional[CommandHandler] = None
        self._event_handler: Optional[EventHandler] = None

    def _get_prefix(self, bot: commands.Bot, message: discord.Message) -> list[str]:
        prefix = self.config.get("prefix", "!")
        return commands.when_mentioned_or(prefix)(bot, message)

    async def setup_hook(self) -> None:
        self._config_loader = ConfigLoader()
        self._config_loader.validate_all()

        self.config = self._config_loader.load("bot.json")
        self.emojis_config = self._config_loader.load("emojis.json")
        self.colors = self._config_loader.load("colors.json")
        db_config = self._config_loader.load("database.json")

        self.logger = get_logger("BotClient")
        self.logger.info("Configuration loaded successfully")

        self.db = DBManager(db_config)
        await self.db.connect()
        self.logger.info("Database connected")

        from utils.cooldowns import CooldownManager
        self.cooldown_manager = CooldownManager()
        self.logger.info("Cooldown manager initialized")

        self._event_handler = EventHandler(self)
        self._event_handler.register()

        self._command_handler = CommandHandler(self)
        await self._command_handler.setup_prefix_commands()

        await self.add_cog(ErrorHandler(self))

        self._addon_loader = AddonLoader(self)
        await self._addon_loader.load_all()

        await self._command_handler.sync_commands()

        self.logger.info("Bot setup complete")

    async def on_ready(self) -> None:
        assert self.logger is not None
        assert self.user is not None

        guild_count = len(self.guilds)
        user_count = sum(g.member_count or 0 for g in self.guilds)
        addon_names = [a.get("name", a.get("id", "unknown")) for a in self.addons_loaded]

        self.logger.info(f"Logged in as {self.user.name}")
        self.logger.info(f"Serving {guild_count} guilds with {user_count} users")
        if addon_names:
            self.logger.info(f"Loaded addons: {', '.join(addon_names)}")

        config = self.config or {}
        perms = config.get("invite_permissions", 8)
        invite_url = discord.utils.oauth_url(
            self.user.id,
            permissions=discord.Permissions(permissions=perms),
        )
        self.logger.info(f"Invite URL: {invite_url}")

        status_type_str = config.get("status", {}).get("type", "watching")
        status_text = config.get("status", {}).get("text", "{guilds} servers | {prefix}help")
        status_text = status_text.replace("{guilds}", str(guild_count))
        status_text = status_text.replace("{prefix}", config.get("prefix", "!"))

        status_type_map = {
            "playing": discord.ActivityType.playing,
            "watching": discord.ActivityType.watching,
            "listening": discord.ActivityType.listening,
            "competing": discord.ActivityType.competing,
        }
        activity_type = status_type_map.get(status_type_str, discord.ActivityType.watching)
        await self.change_presence(
            activity=discord.Activity(type=activity_type, name=status_text),
        )

        success_log(self.logger, "Bot is ready!")

    async def close(self) -> None:
        if self.logger:
            self.logger.info("Shutting down...")
        if self.db:
            await self.db.close()
        await super().close()
