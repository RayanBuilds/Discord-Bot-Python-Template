#!/usr/bin/env python3
import json
import os
import re
from pathlib import Path


def to_snake_case(name: str) -> str:
    name = re.sub(r"[^a-zA-Z0-9\s]", "", name)
    name = re.sub(r"\s+", "_", name.strip().lower())
    return name


def main() -> None:
    print("Addon Scaffolder")
    print("=" * 40)

    name = input("Addon name? ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    addon_id = to_snake_case(name)
    description = input("Description? ").strip()
    author = input("Author name? ").strip()

    addon_dir = Path("addons") / addon_id
    if addon_dir.exists():
        print(f"Addon directory already exists at {addon_dir}")
        return

    os.makedirs(addon_dir / "commands", exist_ok=True)
    os.makedirs(addon_dir / "events", exist_ok=True)

    manifest = {
        "name": name,
        "id": addon_id,
        "version": "1.0.0",
        "description": description or f"The {name} addon",
        "author": author or "Unknown",
        "requires": [],
        "min_discord_py": "2.3.0",
        "enabled": True,
    }

    with open(addon_dir / "addon.json", "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

    (addon_dir / "__init__.py").write_text("")

    (addon_dir / "commands" / "__init__.py").write_text("")

    ping_py = f'''import discord
from discord import app_commands
from discord.ext import commands
from utils.embed import EmbedBuilder


class {name.replace(" ", "")}Commands(commands.Cog, name="{name}"):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="{addon_id}", description="{description or f'Commands for {name}'}")
    async def {addon_id}_cmd(self, interaction: discord.Interaction) -> None:
        embed = (
            EmbedBuilder(self.bot)
            .success("Hello from {name}!")
            .description("This addon is working.")
            .timestamp()
            .build()
        )
        await interaction.response.send_message(embed=embed)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog({name.replace(" ", "")}Commands(bot))
'''
    (addon_dir / "commands" / f"{addon_id}.py").write_text(ping_py)

    (addon_dir / "events" / "__init__.py").write_text("")

    on_join_py = '''import discord
from discord.ext import commands


class OnGuildJoin(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @commands.Cog.listener()
    async def on_guild_join(self, guild: discord.Guild) -> None:
        print(f"Joined guild: {guild.name}")


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(OnGuildJoin(bot))
'''
    (addon_dir / "events" / "on_guild_join.py").write_text(on_join_py)

    print()
    print(f"  ✅ Addon \"{name}\" created at addons/{addon_id}/")
    print(f"  → Enable it: add \"{addon_id}\" to configs/addons.json enabled list")
    print("  → Then restart the bot or use /reload {addon_id}")


if __name__ == "__main__":
    main()
