import datetime

import discord
from discord import app_commands
from discord.ext import commands

from utils.embed import EmbedBuilder

_DAILY_REWARD = 100
_COOLDOWN_HOURS = 24


class DailyCommands(commands.Cog, name="EconomyDaily"):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="daily", description="Claim your daily coin reward")
    async def daily(self, interaction: discord.Interaction) -> None:
        db = getattr(self.bot, "db", None)
        if db is None:
            embed = (
                EmbedBuilder(self.bot)
                .error("Database Unavailable")
                .description("The database is not connected.")
                .build()
            )
            await interaction.response.send_message(embed=embed)
            return

        guild_id = interaction.guild_id or 0
        user_id = interaction.user.id

        row = await db.fetchone(
            "SELECT last_daily FROM economy WHERE user_id = ? AND guild_id = ?",
            (user_id, guild_id),
        )

        now = datetime.datetime.now(datetime.timezone.utc)
        if row and row.get("last_daily"):
            last_daily = datetime.datetime.fromisoformat(row["last_daily"])
            elapsed = (now - last_daily).total_seconds()
            if elapsed < _COOLDOWN_HOURS * 3600:
                remaining = int(_COOLDOWN_HOURS * 3600 - elapsed)
                hours, remainder = divmod(remaining, 3600)
                minutes, _ = divmod(remainder, 60)
                embed = (
                    EmbedBuilder(self.bot)
                    .warning("Already Claimed")
                    .description(f"Come back in **{hours}h {minutes}m** for your next daily reward.")
                    .build()
                )
                await interaction.response.send_message(embed=embed)
                return

        if row:
            await db.execute(
                "UPDATE economy SET coins = coins + ?, last_daily = ? WHERE user_id = ? AND guild_id = ?",
                (_DAILY_REWARD, now.isoformat(), user_id, guild_id),
            )
        else:
            await db.execute(
                "INSERT INTO economy (user_id, guild_id, coins, last_daily) VALUES (?, ?, ?, ?)",
                (user_id, guild_id, _DAILY_REWARD, now.isoformat()),
            )

        emoji = getattr(self.bot, "emojis_config", {})
        coin_emoji = emoji.get("coin", "🪙")
        embed = (
            EmbedBuilder(self.bot)
            .success("Daily Reward Claimed!")
            .description(f"You received **{_DAILY_REWARD}** {coin_emoji}")
            .timestamp()
            .build()
        )
        await interaction.response.send_message(embed=embed)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(DailyCommands(bot))
