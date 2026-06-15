from typing import Any, Optional

import discord


class EmbedBuilder:
    def __init__(self, bot: Any) -> None:
        self._bot = bot
        self._embed = discord.Embed()

    def _resolve_color(self, color_key: str) -> int:
        colors = getattr(self._bot, "colors", None) or {}
        hex_color = colors.get(color_key, "#5865F2")
        return int(hex_color.lstrip("#"), 16)

    def _resolve_emoji(self, emoji_key: str) -> str:
        emojis = getattr(self._bot, "emojis_config", None) or {}
        return emojis.get(emoji_key, "")

    def success(self, title: str) -> "EmbedBuilder":
        emoji = self._resolve_emoji("success")
        self._embed.title = f"{emoji} {title}" if emoji else title
        self._embed.color = self._resolve_color("success")
        return self

    def error(self, title: str) -> "EmbedBuilder":
        emoji = self._resolve_emoji("error")
        self._embed.title = f"{emoji} {title}" if emoji else title
        self._embed.color = self._resolve_color("error")
        return self

    def warning(self, title: str) -> "EmbedBuilder":
        emoji = self._resolve_emoji("warning")
        self._embed.title = f"{emoji} {title}" if emoji else title
        self._embed.color = self._resolve_color("warning")
        return self

    def info(self, title: str) -> "EmbedBuilder":
        emoji = self._resolve_emoji("info")
        self._embed.title = f"{emoji} {title}" if emoji else title
        self._embed.color = self._resolve_color("info")
        return self

    def loading(self, title: str) -> "EmbedBuilder":
        emoji = self._resolve_emoji("loading")
        self._embed.title = f"{emoji} {title}" if emoji else title
        self._embed.color = self._resolve_color("loading")
        return self

    def description(self, text: str) -> "EmbedBuilder":
        self._embed.description = text
        return self

    def add_field(self, name: str, value: str, inline: bool = False) -> "EmbedBuilder":
        self._embed.add_field(name=name, value=value, inline=inline)
        return self

    def footer(self, text: str, icon_url: Optional[str] = None) -> "EmbedBuilder":
        self._embed.set_footer(text=text, icon_url=icon_url)
        return self

    def thumbnail(self, url: str) -> "EmbedBuilder":
        self._embed.set_thumbnail(url=url)
        return self

    def image(self, url: str) -> "EmbedBuilder":
        self._embed.set_image(url=url)
        return self

    def timestamp(self) -> "EmbedBuilder":
        self._embed.timestamp = discord.utils.utcnow()
        return self

    def build(self) -> discord.Embed:
        config = getattr(self._bot, "config", None) or {}
        version = config.get("version", "1.0.0")
        bot_name = "Bot"
        if hasattr(self._bot, "user") and self._bot.user:
            bot_name = self._bot.user.name
        if not self._embed.footer:
            avatar_url = None
            if hasattr(self._bot, "user") and self._bot.user and self._bot.user.avatar:
                avatar_url = self._bot.user.avatar.url
            self._embed.set_footer(text=f"{bot_name} v{version}", icon_url=avatar_url)
        return self._embed
