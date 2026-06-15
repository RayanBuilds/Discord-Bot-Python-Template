import random

import discord
from discord import app_commands
from discord.ext import commands

from utils.embed import EmbedBuilder

_RESPONSES = [
    "It is certain.", "It is decidedly so.", "Without a doubt.",
    "Yes definitely.", "You may rely on it.", "As I see it, yes.",
    "Most likely.", "Outlook good.", "Yes.", "Signs point to yes.",
    "Reply hazy, try again.", "Ask again later.", "Better not tell you now.",
    "Cannot predict now.", "Concentrate and ask again.",
    "Don't count on it.", "My reply is no.", "My sources say no.",
    "Outlook not so good.", "Very doubtful.",
]


class EightBallCommands(commands.Cog, name="FunEightBall"):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="8ball", description="Ask the magic 8-ball a question")
    @app_commands.describe(question="Your question for the 8-ball")
    async def eightball(self, interaction: discord.Interaction, question: str) -> None:
        answer = random.choice(_RESPONSES)
        embed = (
            EmbedBuilder(self.bot)
            .info("🎱 Magic 8-Ball")
            .add_field("Question", question, inline=False)
            .add_field("Answer", answer, inline=False)
            .timestamp()
            .build()
        )
        await interaction.response.send_message(embed=embed)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(EightBallCommands(bot))
