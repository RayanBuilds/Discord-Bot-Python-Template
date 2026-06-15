import random

import discord
from discord import app_commands
from discord.ext import commands

from utils.embed import EmbedBuilder

_MEMES = [
    ("Why did the developer go broke?", "Because he used up all his cache!"),
    ("Why do programmers prefer dark mode?", "Because light attracts bugs!"),
    ("What's a programmer's favorite hangout place?", "The Foo Bar!"),
    ("Why did the Python programmer wear glasses?", "Because he couldn't C#."),
    ("How many programmers does it take to change a light bulb?", "None, that's a hardware problem."),
]


class MemeCommands(commands.Cog, name="FunMeme"):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="meme", description="Get a random funny meme (text)")
    async def meme(self, interaction: discord.Interaction) -> None:
        setup_line, punchline = random.choice(_MEMES)
        embed = (
            EmbedBuilder(self.bot)
            .info("😂 Random Meme")
            .description(f"**{setup_line}**\n\n{punchline}")
            .timestamp()
            .build()
        )
        await interaction.response.send_message(embed=embed)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(MemeCommands(bot))
