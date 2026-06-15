import os
import platform

import discord
from discord import app_commands
from discord.ext import commands

from utils.embed import EmbedBuilder


class InfoCommands(commands.Cog, name="Info"):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="info", description="Display bot statistics and information")
    async def info(self, interaction: discord.Interaction) -> None:
        config = getattr(self.bot, "config", None) or {}
        guild_count = len(self.bot.guilds)
        user_count = sum(g.member_count or 0 for g in self.bot.guilds)
        version = config.get("version", "1.0.0")

        process = os.getpid()
        memory_mb = 0
        try:
            import psutil
            proc = psutil.Process(process)
            memory_mb = proc.memory_info().rss / 1024 / 1024
        except ImportError:
            memory_mb = 0.0

        embed = (
            EmbedBuilder(self.bot)
            .info("Bot Information")
            .add_field("Version", version, inline=True)
            .add_field("Guilds", str(guild_count), inline=True)
            .add_field("Users", str(user_count), inline=True)
            .add_field("Python", platform.python_version(), inline=True)
            .add_field("discord.py", discord.__version__, inline=True)
            .add_field("Platform", platform.system(), inline=True)
            .add_field("Memory", f"{memory_mb:.1f} MB" if memory_mb else "N/A", inline=True)
            .add_field("Latency", f"{round(self.bot.latency * 1000)}ms", inline=True)
            .timestamp()
            .build()
        )
        await interaction.response.send_message(embed=embed)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(InfoCommands(bot))
