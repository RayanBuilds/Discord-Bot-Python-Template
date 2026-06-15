import discord
from discord import app_commands
from discord.ext import commands

from utils.embed import EmbedBuilder
from utils.permissions import PermissionLevel, require_permission


class PurgeCommands(commands.Cog, name="ModerationPurge"):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="purge", description="Bulk delete messages in a channel")
    @app_commands.describe(amount="Number of messages to delete (1-100)")
    @require_permission(PermissionLevel.MODERATOR)
    async def purge(
        self,
        interaction: discord.Interaction,
        amount: int,
    ) -> None:
        if not interaction.guild:
            embed = EmbedBuilder(self.bot).error("Error").description("This command can only be used in a server.").build()
            await interaction.response.send_message(embed=embed)
            return

        if amount < 1 or amount > 100:
            embed = (
                EmbedBuilder(self.bot)
                .error("Invalid Amount")
                .description("You can purge between 1 and 100 messages.")
                .build()
            )
            await interaction.response.send_message(embed=embed)
            return

        if not isinstance(interaction.channel, discord.TextChannel):
            embed = (
                EmbedBuilder(self.bot)
                .error("Invalid Channel")
                .description("This command can only be used in text channels.")
                .build()
            )
            await interaction.response.send_message(embed=embed)
            return

        try:
            deleted = await interaction.channel.purge(limit=amount)
        except discord.Forbidden:
            embed = (
                EmbedBuilder(self.bot)
                .error("Cannot Purge")
                .description("I don't have permission to delete messages in this channel.")
                .build()
            )
            await interaction.response.send_message(embed=embed)
            return

        embed = (
            EmbedBuilder(self.bot)
            .success("Messages Purged")
            .description(f"Deleted **{len(deleted)}** messages.")
            .timestamp()
            .build()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(PurgeCommands(bot))
