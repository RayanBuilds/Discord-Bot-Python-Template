import discord
from discord import app_commands
from discord.ext import commands

from utils.embed import EmbedBuilder


class PayCommands(commands.Cog, name="EconomyPay"):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="pay", description="Send coins to another user")
    @app_commands.describe(user="The user to send coins to", amount="The amount of coins to send")
    async def pay(
        self,
        interaction: discord.Interaction,
        user: discord.User,
        amount: int,
    ) -> None:
        if amount <= 0:
            embed = (
                EmbedBuilder(self.bot)
                .error("Invalid Amount")
                .description("You must send a positive amount of coins.")
                .build()
            )
            await interaction.response.send_message(embed=embed)
            return

        if user.id == interaction.user.id:
            embed = (
                EmbedBuilder(self.bot)
                .error("Invalid Target")
                .description("You cannot send coins to yourself.")
                .build()
            )
            await interaction.response.send_message(embed=embed)
            return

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
        sender_id = interaction.user.id

        sender_row = await db.fetchone(
            "SELECT coins FROM economy WHERE user_id = ? AND guild_id = ?",
            (sender_id, guild_id),
        )
        sender_coins = sender_row["coins"] if sender_row else 0

        if sender_coins < amount:
            embed = (
                EmbedBuilder(self.bot)
                .error("Insufficient Funds")
                .description(f"You only have **{sender_coins}** coins, but you need **{amount}**.")
                .build()
            )
            await interaction.response.send_message(embed=embed)
            return

        await db.execute(
            "UPDATE economy SET coins = coins - ? WHERE user_id = ? AND guild_id = ?",
            (amount, sender_id, guild_id),
        )

        receiver_row = await db.fetchone(
            "SELECT coins FROM economy WHERE user_id = ? AND guild_id = ?",
            (user.id, guild_id),
        )
        if receiver_row:
            await db.execute(
                "UPDATE economy SET coins = coins + ? WHERE user_id = ? AND guild_id = ?",
                (amount, user.id, guild_id),
            )
        else:
            await db.execute(
                "INSERT INTO economy (user_id, guild_id, coins) VALUES (?, ?, ?)",
                (user.id, guild_id, amount),
            )

        emoji = getattr(self.bot, "emojis_config", {})
        coin_emoji = emoji.get("coin", "🪙")
        embed = (
            EmbedBuilder(self.bot)
            .success("Payment Sent!")
            .description(f"Sent **{amount}** {coin_emoji} to {user.mention}")
            .timestamp()
            .build()
        )
        await interaction.response.send_message(embed=embed)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(PayCommands(bot))
