<p align="center">
  <img src="https://img.shields.io/badge/python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/discord.py-2.3%2B-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="discord.py">
  <img src="https://img.shields.io/badge/pydantic-v2-E92063?style=for-the-badge&logo=pydantic&logoColor=white" alt="Pydantic">
  <img src="https://img.shields.io/badge/license-MIT-green?style=for-the-badge" alt="License">
</p>

<h1 align="center">Discord Bot Python Template</h1>

<p align="center">
  A production-ready, modular Discord bot framework built for scale.<br>
  Addon system • Slash commands • Permissions • Database • CLI tools
</p>

<p align="center">
  <a href="#quick-start">Quick Start</a> •
  <a href="#features">Features</a> •
  <a href="#project-structure">Structure</a> •
  <a href="#docs">Docs</a> •
  <a href="#creating-an-addon">Addons</a>
</p>

---

## Quick Start

```bash
# Clone and enter
git clone https://github.com/RayanBuilds/Discord-Bot-Python-Template.git
cd Discord-Bot-Python-Template

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Add your Discord bot token to .env

# Launch
python main.py
```

> **First time?** See [GETTING_STARTED.md](docs/GETTING_STARTED.md) for a step-by-step walkthrough — from creating a Discord application to your first `/ping`.

---

## Features

| Capability | Description |
|---|---|
| **Addon System** | Auto-discover, dependency resolution (topological sort), hot-reload |
| **Slash Commands** | Full `app_commands` support with global/guild sync management |
| **Permission System** | 5-tier levels (`EVERYONE` → `BOT_OWNER`) with role-based overrides |
| **Pydantic Configs** | Validated JSON configuration with dot-notation access and sensible defaults |
| **Rich Logging** | Colored console output + rotating file handler (10 MB, 5 backups) |
| **Embed Builder** | Fluent API with preset styles (success/error/warning/info/loading) |
| **Async Database** | SQLite with auto-migrations, swappable backend interface |
| **Cooldown Manager** | Per-user, per-guild, and per-command rate limiting |
| **Error Handling** | Global error cog with user-friendly embed responses |
| **CLI Tools** | Interactive addon scaffolder + config validator |

---

## Project Structure

```
├── main.py                         # Entry point
├── configs/                        # JSON configuration files
│   ├── bot.json                    #   Token, prefix, owners, status
│   ├── emojis.json                 #   Emoji presets
│   ├── colors.json                 #   Color palette
│   ├── permissions.json            #   Role-based permission overrides
│   ├── database.json               #   DB backend config
│   └── addons.json                 #   Addon enable/disable list
│
├── core/                           # Framework core
│   ├── client.py                   #   BotClient — extends commands.Bot
│   ├── addon_loader.py             #   Addon discovery + dependency resolution
│   ├── command_handler.py          #   Slash/prefix command sync
│   ├── event_handler.py            #   Event listener registration
│   └── error_handler.py            #   Global error handling cog
│
├── utils/                          # Utility layer
│   ├── config.py                   #   ConfigLoader with Pydantic v2 models
│   ├── logger.py                   #   Rich console + rotating file handler
│   ├── embed.py                    #   EmbedBuilder fluent chainable API
│   ├── permissions.py              #   PermissionLevel enum + decorators
│   ├── cooldowns.py                #   Rate limiter (user/guild/command)
│   ├── database.py                 #   DBManager async wrapper
│   └── helpers.py                  #   format_time, truncate, paginate, parse_duration
│
├── addons/                         # Modular addons
│   └── core/                       #   Built-in (always loaded)
│       ├── commands/
│       │   ├── ping.py             #     /ping — latency + uptime
│       │   ├── info.py             #     /info — bot stats
│       │   └── help.py             #     /help — command browser
│       └── events/
│           └── on_guild_join.py    #     Welcome DM on server join
│
├── examples/                       # Runnable example addons
│   ├── economy/                    #   /balance, /daily, /pay, /leaderboard
│   ├── moderation/                 #   /ban, /kick, /mute, /warn, /purge
│   └── fun/                        #   /roll, /8ball, /meme
│
├── scripts/                        # Developer tooling
│   ├── create_addon.py             #   Interactive addon scaffolder
│   └── validate_configs.py         #   Config integrity checker
│
├── docs/                           # Full documentation
│   ├── GETTING_STARTED.md
│   ├── ADDON_DEVELOPMENT.md
│   ├── CONFIGURATION.md
│   ├── COMMANDS.md
│   ├── DATABASE.md
│   └── API_REFERENCE.md
│
├── migrations/                     # SQL migration files
├── logs/                           # Rotating log output
└── data/                           # Runtime data (e.g. SQLite DB)
```

---

## Built-in Commands

| Command | Description | Permission |
|---|---|---|
| `/ping` | Latency, uptime, websocket status | Everyone |
| `/info` | Bot version, guild/user count, system info | Everyone |
| `/help` | Paginated command and addon browser | Everyone |

Enable example addons in `configs/addons.json` for economy, moderation, and fun commands.

---

## Creating an Addon

```bash
python scripts/create_addon.py
```

Or scaffold manually:

```
addons/my_addon/
├── addon.json         # Manifest: name, id, version, dependencies
├── commands/          # Slash command cogs (one file per group)
│   ├── __init__.py
│   └── greet.py
└── events/            # Event listeners
    ├── __init__.py
    └── on_ready.py
```

Every command file exports an `async setup(bot)` function. See [ADDON_DEVELOPMENT.md](docs/ADDON_DEVELOPMENT.md) for the full guide.

---

## Docs

| Document | Contents |
|---|---|
| [Getting Started](docs/GETTING_STARTED.md) | Setup from scratch, invite flow, first command |
| [Addon Development](docs/ADDON_DEVELOPMENT.md) | Full addon creation guide with examples |
| [Configuration](docs/CONFIGURATION.md) | Every config key documented |
| [Commands](docs/COMMANDS.md) | All built-in and example commands |
| [Database](docs/DATABASE.md) | DBManager API, migrations, patterns |
| [API Reference](docs/API_REFERENCE.md) | Every public class, method, and signature |

---

<p align="center">
  Built by <a href="https://github.com/RayanBuilds">Rayan Builds</a><br>
  <sub>Precision • Intentional Design • Technical Excellence</sub>
</p>

<p align="center">
  <a href="https://github.com/RayanBuilds/Discord-Bot-Python-Template">
    <img src="https://img.shields.io/github/stars/RayanBuilds/Discord-Bot-Python-Template?style=social" alt="Stars">
  </a>
  <a href="https://github.com/RayanBuilds/Discord-Bot-Python-Template/fork">
    <img src="https://img.shields.io/github/forks/RayanBuilds/Discord-Bot-Python-Template?style=social" alt="Forks">
  </a>
</p>
