import discord
from discord.ext import commands


class ModerationAutoMod(commands.Cog, name="ModerationAutoMod"):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot
        self._banned_words: list[str] = []

    @commands.Cog.listener()
    async def on_message(self, message: discord.Message) -> None:
        if message.author.bot:
            return

        if self._banned_words:
            content_lower = message.content.lower()
            for word in self._banned_words:
                if word in content_lower:
                    try:
                        await message.delete()
                    except discord.Forbidden:
                        pass
                    break


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(ModerationAutoMod(bot))
