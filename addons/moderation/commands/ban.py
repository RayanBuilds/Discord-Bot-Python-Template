import discord
from discord import app_commands
from discord.ext import commands

from utils.embed import EmbedBuilder
from utils.permissions import PermissionLevel, require_permission


class BanCommands(commands.Cog, name="Moderation"):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="ban", description="Ban a user from the server")
    @app_commands.describe(user="The user to ban", reason="The reason for the ban")
    @require_permission(PermissionLevel.ADMINISTRATOR)
    async def ban(
        self,
        interaction: discord.Interaction,
        user: discord.User,
        reason: str = "No reason provided",
    ) -> None:
        if not interaction.guild:
            embed = EmbedBuilder(self.bot).error("Error").description("This command can only be used in a server.").build()
            await interaction.response.send_message(embed=embed)
            return

        try:
            await interaction.guild.ban(user, reason=reason)
        except discord.Forbidden:
            embed = (
                EmbedBuilder(self.bot)
                .error("Cannot Ban")
                .description("I don't have permission to ban that user.")
                .build()
            )
            await interaction.response.send_message(embed=embed)
            return

        embed = (
            EmbedBuilder(self.bot)
            .success("User Banned")
            .description(f"{user.mention} has been banned.")
            .add_field("Reason", reason, inline=False)
            .timestamp()
            .build()
        )
        await interaction.response.send_message(embed=embed)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(BanCommands(bot))
