import discord
from discord import app_commands
from discord.ext import commands

from utils.embed import EmbedBuilder


class BalanceCommands(commands.Cog, name="Economy"):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="balance", description="Check your coin balance")
    @app_commands.describe(user="The user to check balance for (defaults to yourself)")
    async def balance(
        self,
        interaction: discord.Interaction,
        user: discord.User = None,
    ) -> None:
        target = user or interaction.user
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

        row = await db.fetchone(
            "SELECT coins FROM economy WHERE user_id = ? AND guild_id = ?",
            (target.id, interaction.guild_id or 0),
        )
        coins = row["coins"] if row else 0

        emoji = getattr(self.bot, "emojis_config", {})
        coin_emoji = emoji.get("coin", "🪙")
        embed = (
            EmbedBuilder(self.bot)
            .info("Balance")
            .description(f"{target.mention} has **{coins}** {coin_emoji}")
            .timestamp()
            .build()
        )
        await interaction.response.send_message(embed=embed)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(BalanceCommands(bot))
