import time

import discord
from discord import app_commands
from discord.ext import commands

from utils.embed import EmbedBuilder


class PingCommands(commands.Cog, name="Ping"):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot
        self._start_time = time.time()

    @app_commands.command(name="ping", description="Check the bot's latency and uptime")
    async def ping(self, interaction: discord.Interaction) -> None:
        latency = round(self.bot.latency * 1000)
        uptime_seconds = int(time.time() - self._start_time)
        uptime_str = self._format_uptime(uptime_seconds)

        embed = (
            EmbedBuilder(self.bot)
            .success("Pong!")
            .description("Bot is online and responding.")
            .add_field("Latency", f"{latency}ms", inline=True)
            .add_field("Uptime", uptime_str, inline=True)
            .add_field("Websocket Status", "Connected", inline=True)
            .timestamp()
            .build()
        )
        await interaction.response.send_message(embed=embed)

    @staticmethod
    def _format_uptime(seconds: int) -> str:
        days, remainder = divmod(seconds, 86400)
        hours, remainder = divmod(remainder, 3600)
        minutes, secs = divmod(remainder, 60)
        parts = []
        if days > 0:
            parts.append(f"{days}d")
        if hours > 0:
            parts.append(f"{hours}h")
        if minutes > 0:
            parts.append(f"{minutes}m")
        parts.append(f"{secs}s")
        return " ".join(parts)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(PingCommands(bot))
