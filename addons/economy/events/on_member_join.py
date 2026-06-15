import discord
from discord.ext import commands

_STARTING_COINS = 50


class EconomyOnJoin(commands.Cog, name="EconomyOnJoin"):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @commands.Cog.listener()
    async def on_member_join(self, member: discord.Member) -> None:
        if member.bot:
            return

        db = getattr(self.bot, "db", None)
        if db is None:
            return

        existing = await db.fetchone(
            "SELECT user_id FROM economy WHERE user_id = ? AND guild_id = ?",
            (member.id, member.guild.id),
        )
        if existing is None:
            await db.execute(
                "INSERT INTO economy (user_id, guild_id, coins, last_daily) VALUES (?, ?, ?, NULL)",
                (member.id, member.guild.id, _STARTING_COINS),
            )


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(EconomyOnJoin(bot))
