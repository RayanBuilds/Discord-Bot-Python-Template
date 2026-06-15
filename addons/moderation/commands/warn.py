import discord
from discord import app_commands
from discord.ext import commands

from utils.embed import EmbedBuilder
from utils.permissions import PermissionLevel, require_permission


class WarnCommands(commands.Cog, name="ModerationWarn"):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="warn", description="Warn a member")
    @app_commands.describe(member="The member to warn", reason="The reason for the warning")
    @require_permission(PermissionLevel.MODERATOR)
    async def warn(
        self,
        interaction: discord.Interaction,
        member: discord.Member,
        reason: str = "No reason provided",
    ) -> None:
        if not interaction.guild:
            embed = EmbedBuilder(self.bot).error("Error").description("This command can only be used in a server.").build()
            await interaction.response.send_message(embed=embed)
            return

        db = getattr(self.bot, "db", None)
        if db:
            await db.execute(
                "INSERT INTO warnings (user_id, guild_id, moderator_id, reason, created_at) VALUES (?, ?, ?, ?, datetime('now'))",
                (member.id, interaction.guild.id, interaction.user.id, reason),
            )

        embed = (
            EmbedBuilder(self.bot)
            .warning("Member Warned")
            .description(f"{member.mention} has been warned.")
            .add_field("Reason", reason, inline=False)
            .timestamp()
            .build()
        )
        await interaction.response.send_message(embed=embed)

        try:
            dm_embed = (
                EmbedBuilder(self.bot)
                .warning("You have been warned")
                .description(f"Reason: {reason}")
                .build()
            )
            await member.send(embed=dm_embed)
        except discord.Forbidden:
            pass


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(WarnCommands(bot))
