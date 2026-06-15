import discord
from discord import app_commands
from discord.ext import commands

from utils.embed import EmbedBuilder
from utils.helpers import parse_duration
from utils.permissions import PermissionLevel, require_permission


class MuteCommands(commands.Cog, name="ModerationMute"):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="mute", description="Timeout a member")
    @app_commands.describe(member="The member to mute", duration="Duration (e.g. 10m, 1h, 1d)", reason="The reason")
    @require_permission(PermissionLevel.MODERATOR)
    async def mute(
        self,
        interaction: discord.Interaction,
        member: discord.Member,
        duration: str = "10m",
        reason: str = "No reason provided",
    ) -> None:
        if not interaction.guild:
            embed = EmbedBuilder(self.bot).error("Error").description("This command can only be used in a server.").build()
            await interaction.response.send_message(embed=embed)
            return

        td = parse_duration(duration)
        if td is None:
            embed = (
                EmbedBuilder(self.bot)
                .error("Invalid Duration")
                .description("Use a format like `10m`, `1h`, `1d`.")
                .build()
            )
            await interaction.response.send_message(embed=embed)
            return

        try:
            await member.timeout(td, reason=reason)
        except discord.Forbidden:
            embed = (
                EmbedBuilder(self.bot)
                .error("Cannot Mute")
                .description("I don't have permission to mute that member.")
                .build()
            )
            await interaction.response.send_message(embed=embed)
            return

        embed = (
            EmbedBuilder(self.bot)
            .success("Member Muted")
            .description(f"{member.mention} has been muted for **{duration}**.")
            .add_field("Reason", reason, inline=False)
            .timestamp()
            .build()
        )
        await interaction.response.send_message(embed=embed)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(MuteCommands(bot))
