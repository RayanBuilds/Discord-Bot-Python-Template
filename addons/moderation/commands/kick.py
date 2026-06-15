import discord
from discord import app_commands
from discord.ext import commands

from utils.embed import EmbedBuilder
from utils.permissions import PermissionLevel, require_permission


class KickCommands(commands.Cog, name="ModerationKick"):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="kick", description="Kick a user from the server")
    @app_commands.describe(member="The member to kick", reason="The reason for the kick")
    @require_permission(PermissionLevel.MODERATOR)
    async def kick(
        self,
        interaction: discord.Interaction,
        member: discord.Member,
        reason: str = "No reason provided",
    ) -> None:
        if not interaction.guild:
            embed = EmbedBuilder(self.bot).error("Error").description("This command can only be used in a server.").build()
            await interaction.response.send_message(embed=embed)
            return

        try:
            await member.kick(reason=reason)
        except discord.Forbidden:
            embed = (
                EmbedBuilder(self.bot)
                .error("Cannot Kick")
                .description("I don't have permission to kick that member.")
                .build()
            )
            await interaction.response.send_message(embed=embed)
            return

        embed = (
            EmbedBuilder(self.bot)
            .success("Member Kicked")
            .description(f"{member.mention} has been kicked.")
            .add_field("Reason", reason, inline=False)
            .timestamp()
            .build()
        )
        await interaction.response.send_message(embed=embed)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(KickCommands(bot))
