#!/usr/bin/env python3
import asyncio
import os
import sys

from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

from core.client import BotClient
from scripts.validate_configs import main as validate_configs

console = Console()


def display_banner() -> None:
    banner = Text()
    banner.append("discord-bot-base-py", style="bold cyan")
    banner.append("\n")
    banner.append("v1.0.0", style="yellow")
    banner.append(" | ")
    banner.append(f"Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}", style="green")
    banner.append(" | ")

    try:
        import discord
        banner.append(f"discord.py {discord.__version__}", style="blue")
    except ImportError:
        banner.append("discord.py unknown", style="red")

    panel = Panel(banner, title="[bold magenta]Starting Bot[/]", border_style="magenta")
    console.print(panel)


def main() -> None:
    load_dotenv()
    display_banner()

    try:
        validate_configs()
    except SystemExit:
        console.print("[red]Configuration validation failed. Please fix the errors above and try again.[/red]")
        sys.exit(1)

    token = os.getenv("DISCORD_TOKEN")
    if not token:
        console.print("[red]Error: DISCORD_TOKEN not found in environment.[/red]")
        console.print("Make sure you have a .env file with DISCORD_TOKEN=your_token_here")
        sys.exit(1)

    bot = BotClient()

    try:
        asyncio.run(bot.start(token))
    except KeyboardInterrupt:
        console.print("\n[yellow]Shutting down...[/yellow]")
        asyncio.run(bot.close())


if __name__ == "__main__":
    main()
