from __future__ import annotations

import asyncio
import json
from enum import IntEnum
from functools import wraps
from pathlib import Path
from typing import Any, Callable, Optional, TYPE_CHECKING

import discord
from discord import app_commands

if TYPE_CHECKING:
    from core.client import BotClient


class PermissionLevel(IntEnum):
    EVERYONE = 0
    MODERATOR = 1
    ADMINISTRATOR = 2
    GUILD_OWNER = 3
    BOT_OWNER = 4


def _load_permissions() -> dict[str, Any]:
    perms_path = Path("configs/permissions.json")
    if not perms_path.exists():
        return {}
    with open(perms_path, "r", encoding="utf-8") as f:
        return json.load(f)


async def check_permission(
    interaction: discord.Interaction,
    level: PermissionLevel,
    bot: Optional[BotClient] = None,
) -> bool:
    if level == PermissionLevel.EVERYONE:
        return True

    bot = bot or interaction.client
    config = getattr(bot, "config", None) or {}
    owners = config.get("owners", [])

    if level == PermissionLevel.BOT_OWNER:
        return interaction.user.id in owners

    if not interaction.guild:
        return False

    if level == PermissionLevel.GUILD_OWNER:
        return interaction.user.id == interaction.guild.owner_id

    member = interaction.user
    if not isinstance(member, discord.Member):
        try:
            member = await interaction.guild.fetch_member(interaction.user.id)
        except discord.HTTPException:
            return False

    if level == PermissionLevel.ADMINISTRATOR:
        return member.guild_permissions.manage_guild

    if level == PermissionLevel.MODERATOR:
        permissions = _load_permissions()
        guild_id = str(interaction.guild.id)
        guild_perms = permissions.get(guild_id, {})
        mod_roles = guild_perms.get("moderator", [])
        if not mod_roles:
            return member.guild_permissions.manage_messages
        return any(role.id in mod_roles for role in member.roles)

    return False


def require_permission(level: PermissionLevel) -> Callable[..., Any]:
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(func)
        async def wrapper(
            self: Any,
            interaction: discord.Interaction,
            *args: Any,
            **kwargs: Any,
        ) -> None:
            if await check_permission(interaction, level, getattr(self, "bot", None)):
                return await func(self, interaction, *args, **kwargs)

            from utils.embed import EmbedBuilder

            bot = getattr(self, "bot", interaction.client)
            embed = (
                EmbedBuilder(bot)
                .error("Insufficient Permissions")
                .description("You do not have permission to use this command.")
                .build()
            )
            if not interaction.response.is_done():
                await interaction.response.send_message(embed=embed, ephemeral=True)
            else:
                await interaction.followup.send(embed=embed, ephemeral=True)

        return wrapper

    return decorator
