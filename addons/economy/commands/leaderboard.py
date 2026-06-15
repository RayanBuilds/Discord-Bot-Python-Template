import discord
from discord import app_commands
from discord.ext import commands

from utils.embed import EmbedBuilder


class LeaderboardCommands(commands.Cog, name="EconomyLeaderboard"):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="leaderboard", description="Show the top coin holders")
    async def leaderboard(self, interaction: discord.Interaction) -> None:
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
        rows = await db.fetchall(
            "SELECT user_id, coins FROM economy WHERE guild_id = ? ORDER BY coins DESC LIMIT 10",
            (guild_id,),
        )

        if not rows:
            embed = (
                EmbedBuilder(self.bot)
                .info("Leaderboard")
                .description("No one has any coins yet! Use `/daily` to get started.")
                .build()
            )
            await interaction.response.send_message(embed=embed)
            return

        emoji = getattr(self.bot, "emojis_config", {})
        coin_emoji = emoji.get("coin", "🪙")
        star_emoji = emoji.get("star", "⭐")
        medal_emojis = ["🥇", "🥈", "🥉"]

        lines = []
        for i, row in enumerate(rows):
            prefix = medal_emojis[i] if i < 3 else f"`{i + 1}.`"
            user = self.bot.get_user(row["user_id"])
            name = user.name if user else f"Unknown ({row['user_id']})"
            lines.append(f"{prefix} **{name}** — {row['coins']} {coin_emoji}")

        embed = (
            EmbedBuilder(self.bot)
            .info(f"{star_emoji} Coin Leaderboard")
            .description("\n".join(lines))
            .timestamp()
            .build()
        )
        await interaction.response.send_message(embed=embed)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(LeaderboardCommands(bot))
