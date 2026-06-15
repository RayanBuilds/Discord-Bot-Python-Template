import discord
from discord.ext import commands

from utils.embed import EmbedBuilder


class OnGuildJoin(commands.Cog, name="OnGuildJoin"):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @commands.Cog.listener()
    async def on_guild_join(self, guild: discord.Guild) -> None:
        owner = guild.owner
        if owner is None:
            return

        embed = (
            EmbedBuilder(self.bot)
            .success("Thanks for adding me!")
            .description(
                f"Hello! I'm **{self.bot.user.name}**, a modular Discord bot.\n\n"
                f"Use `/help` to see all available commands.\n"
                f"Get started quickly with `/ping` to check latency."
            )
            .add_field("Guild", guild.name, inline=True)
            .add_field("Members", str(guild.member_count or 0), inline=True)
            .timestamp()
            .build()
        )
        try:
            await owner.send(embed=embed)
        except discord.Forbidden:
            pass


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(OnGuildJoin(bot))
