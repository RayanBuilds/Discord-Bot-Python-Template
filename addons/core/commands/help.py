from typing import Any

import discord
from discord import app_commands
from discord.ext import commands

from utils.embed import EmbedBuilder
from utils.helpers import paginate


class HelpCommands(commands.Cog, name="Help"):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="help", description="Browse available commands and addons")
    @app_commands.describe(addon="Filter by addon name (optional)")
    async def help(self, interaction: discord.Interaction, addon: str = "") -> None:
        commands_data: list[dict[str, Any]] = []
        for cog_name, cog in self.bot.cogs.items():
            addon_commands = []
            for cmd in cog.walk_app_commands():
                addon_commands.append({
                    "name": cmd.name,
                    "description": cmd.description or "No description",
                })
            if addon_commands:
                commands_data.append({
                    "addon": cog_name,
                    "commands": addon_commands,
                })

        if addon:
            commands_data = [c for c in commands_data if addon.lower() in c["addon"].lower()]
            if not commands_data:
                embed = (
                    EmbedBuilder(self.bot)
                    .warning("No Results")
                    .description(f"No commands found for addon '{addon}'.")
                    .build()
                )
                await interaction.response.send_message(embed=embed)
                return

        pages = paginate(commands_data, page_size=5)
        current_page = 0
        total_pages = len(pages)

        embed = self._build_help_page(pages[current_page], current_page + 1, total_pages)
        await interaction.response.send_message(embed=embed)

    def _build_help_page(
        self,
        addons_data: list[dict[str, Any]],
        page: int,
        total_pages: int,
    ) -> discord.Embed:
        emoji = getattr(self.bot, "emojis_config", None) or {}
        arrow = emoji.get("arrow_right", "→")
        bullet = emoji.get("bullet", "•")

        embed = (
            EmbedBuilder(self.bot)
            .info("Help - Command Browser")
            .description(f"Use `{arrow}` commands listed below.")
        )

        for addon_entry in addons_data:
            cmd_list = "\n".join(
                f"{bullet} **/{cmd['name']}** - {cmd['description']}"
                for cmd in addon_entry["commands"]
            )
            embed._embed.add_field(
                name=addon_entry["addon"],
                value=cmd_list,
                inline=False,
            )

        embed._embed.set_footer(text=f"Page {page}/{total_pages}")
        return embed._embed


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(HelpCommands(bot))
