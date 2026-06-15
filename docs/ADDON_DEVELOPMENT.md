# Addon Development Guide

## What is an Addon?

An addon is a self-contained module that extends the bot with new commands, event listeners, or both. Addons live in the `addons/` directory and are auto-discovered by the `AddonLoader`.

## Folder Structure

```
addons/my_addon/
├── addon.json        # Manifest file with metadata
├── __init__.py       # Empty init file
├── commands/         # Slash command cogs
│   ├── __init__.py
│   └── greet.py      # One file per command group
└── events/           # Event listener cogs
    ├── __init__.py
    └── on_join.py    # Event listeners
```

## The addon.json Manifest

```json
{
  "name": "My Addon",
  "id": "my_addon",
  "version": "1.0.0",
  "description": "What this addon does",
  "author": "YourName",
  "requires": [],
  "min_discord_py": "2.3.0",
  "enabled": true
}
```

| Field | Type | Description |
|-------|------|-------------|
| `name` | string | Human-readable name |
| `id` | string | Unique identifier (folder name) |
| `version` | string | Semver version |
| `description` | string | Short description |
| `author` | string | Creator name |
| `requires` | array | IDs of addons this depends on |
| `min_discord_py` | string | Minimum discord.py version |
| `enabled` | bool | Whether to load this addon |

## Writing Your First Slash Command

Create `addons/my_addon/commands/greet.py`:

```python
import discord
from discord import app_commands
from discord.ext import commands
from utils.embed import EmbedBuilder

class GreetCommands(commands.Cog, name="Greet"):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot
        self.emoji = bot.emojis_config
        self.config = bot.config

    @app_commands.command(name="greet", description="Send a friendly greeting")
    @app_commands.describe(user="The user to greet (defaults to yourself)")
    async def greet(self, interaction: discord.Interaction, user: discord.Member = None) -> None:
        target = user or interaction.user
        embed = (
            EmbedBuilder(self.bot)
            .success(f"Hello, {target.display_name}!")
            .description(f"Welcome to the server, {target.mention}!")
            .timestamp()
            .build()
        )
        await interaction.response.send_message(embed=embed)

async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(GreetCommands(bot))
```

## Writing Event Listeners

Create `addons/my_addon/events/on_ready.py`:

```python
import discord
from discord.ext import commands

class ReadyEvents(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @commands.Cog.listener()
    async def on_ready(self) -> None:
        print("My addon is ready!")

async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(ReadyEvents(bot))
```

## Using EmbedBuilder

```python
from utils.embed import EmbedBuilder

embed = (
    EmbedBuilder(self.bot)
    .success("Title")                    # Green embed with success emoji
    .description("Description text")
    .add_field("Name", "Value", inline=True)
    .footer("Footer text")
    .thumbnail("https://example.com/image.png")
    .timestamp()                         # Adds current timestamp
    .build()                             # Returns discord.Embed
)
```

Available presets: `.success()`, `.error()`, `.warning()`, `.info()`, `.loading()`

Chain methods: `.description()`, `.add_field()`, `.footer()`, `.thumbnail()`, `.image()`, `.timestamp()`

## Using Emojis

```python
emojis = self.bot.emojis_config
await interaction.response.send_message(f"{emojis['coin']} You earned 100 coins!")
```

Available keys: `success`, `error`, `warning`, `loading`, `info`, `coin`, `star`, `arrow_right`, `bullet`, `separator`

## Using the Database

```python
db = self.bot.db

# Insert
await db.execute(
    "INSERT INTO users (user_id, name) VALUES (?, ?)",
    (interaction.user.id, interaction.user.name),
)

# Fetch one
user = await db.fetchone("SELECT * FROM users WHERE user_id = ?", (user_id,))

# Fetch all
users = await db.fetchall("SELECT * FROM users ORDER BY coins DESC LIMIT 10")
```

## Applying Permission Levels

```python
from utils.permissions import PermissionLevel, require_permission

@app_commands.command(name="admin-only", description="Admin only command")
@require_permission(PermissionLevel.ADMINISTRATOR)
async def admin_cmd(self, interaction: discord.Interaction) -> None:
    ...
```

Levels: `EVERYONE`, `MODERATOR`, `ADMINISTRATOR`, `GUILD_OWNER`, `BOT_OWNER`

## Using Cooldowns

```python
from utils.cooldowns import CooldownManager

# In your cog:
cooldowns = CooldownManager()

@app_commands.command(name="daily", description="Daily reward")
async def daily(self, interaction: discord.Interaction) -> None:
    if not self.cooldowns.check_user(interaction.user.id, "daily", 86400):
        remaining = self.cooldowns.get_user_remaining(interaction.user.id, "daily", 86400)
        # Tell user to wait
        return
    self.cooldowns.set_user(interaction.user.id, "daily")
    # Grant reward
```

## Error Handling

```python
try:
    await member.ban(reason=reason)
except discord.Forbidden:
    embed = EmbedBuilder(self.bot).error("Permission Error").description("I cannot ban that user.").build()
    await interaction.response.send_message(embed=embed)
```

## Enabling/Disabling Addons

Edit `configs/addons.json`:

```json
{
  "enabled": ["core", "my_addon"],
  "disabled": ["economy"]
}
```

## Using the CLI Scaffolder

```bash
python scripts/create_addon.py
```

This interactive tool creates all required files with a working example command.

## How Reload Works

Use `/reload <addon_id>` to reload an addon without restarting the bot. The addon's cogs are removed and re-registered.
