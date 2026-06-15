import random

import discord
from discord import app_commands
from discord.ext import commands

from utils.embed import EmbedBuilder


class RollCommands(commands.Cog, name="Fun"):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="roll", description="Roll a dice with custom sides")
    @app_commands.describe(sides="Number of sides on the dice (default: 6)", count="Number of dice to roll (default: 1)")
    async def roll(
        self,
        interaction: discord.Interaction,
        sides: int = 6,
        count: int = 1,
    ) -> None:
        if sides < 2:
            embed = EmbedBuilder(self.bot).error("Invalid Sides").description("A dice must have at least 2 sides.").build()
            await interaction.response.send_message(embed=embed)
            return
        if count < 1 or count > 20:
            embed = EmbedBuilder(self.bot).error("Invalid Count").description("You can roll between 1 and 20 dice at once.").build()
            await interaction.response.send_message(embed=embed)
            return

        results = [random.randint(1, sides) for _ in range(count)]
        total = sum(results)
        results_str = ", ".join(str(r) for r in results)

        embed = (
            EmbedBuilder(self.bot)
            .info(f"🎲 Rolled {count}d{sides}")
            .description(f"**Results:** {results_str}")
            .add_field("Total", str(total), inline=True)
            .timestamp()
            .build()
        )
        await interaction.response.send_message(embed=embed)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(RollCommands(bot))
