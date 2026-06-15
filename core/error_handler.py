from __future__ import annotations

import logging
import traceback
from typing import Any

import discord
from discord import app_commands
from discord.ext import commands

from utils.embed import EmbedBuilder
from utils.logger import get_logger


class ErrorHandler(commands.Cog, name="ErrorHandler"):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot
        self._logger: logging.Logger = get_logger("ErrorHandler")

    @commands.Cog.listener()
    async def on_command_error(self, ctx: commands.Context, error: Exception) -> None:
        self._logger.error(f"Command error in {ctx.command}: {error}", exc_info=True)

    @commands.Cog.listener()
    async def on_app_command_error(
        self,
        interaction: discord.Interaction,
        error: app_commands.AppCommandError,
    ) -> None:
        if isinstance(error, app_commands.CommandOnCooldown):
            embed = (
                EmbedBuilder(self.bot)
                .warning("Command on Cooldown")
                .description(f"Try again in {error.retry_after:.1f} seconds.")
                .build()
            )
            if not interaction.response.is_done():
                await interaction.response.send_message(embed=embed, ephemeral=True)
            else:
                await interaction.followup.send(embed=embed, ephemeral=True)
            return

        if isinstance(error, app_commands.MissingPermissions):
            embed = (
                EmbedBuilder(self.bot)
                .error("Missing Permissions")
                .description("You don't have the required permissions for this command.")
                .build()
            )
            if not interaction.response.is_done():
                await interaction.response.send_message(embed=embed, ephemeral=True)
            else:
                await interaction.followup.send(embed=embed, ephemeral=True)
            return

        if isinstance(error, app_commands.BotMissingPermissions):
            embed = (
                EmbedBuilder(self.bot)
                .error("Bot Missing Permissions")
                .description("I don't have the required permissions to execute this command.")
                .build()
            )
            if not interaction.response.is_done():
                await interaction.response.send_message(embed=embed, ephemeral=True)
            else:
                await interaction.followup.send(embed=embed, ephemeral=True)
            return

        embed = (
            EmbedBuilder(self.bot)
            .error("An Error Occurred")
            .description("Something went wrong while executing this command. Please try again.")
            .build()
        )
        if not interaction.response.is_done():
            await interaction.response.send_message(embed=embed, ephemeral=True)
        else:
            await interaction.followup.send(embed=embed, ephemeral=True)

        tb = "".join(traceback.format_exception(type(error), error, error.__traceback__))
        self._logger.error(f"Unhandled app command error:\n{tb}")


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(ErrorHandler(bot))
