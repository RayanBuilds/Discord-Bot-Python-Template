# Getting Started

Follow these 8 steps to get the bot up and running.

## Prerequisites

- Python 3.11 or higher
- pip (Python package manager) or Poetry
- A Discord application and bot token

## Steps

### 1. Create a Discord Application

1. Go to https://discord.com/developers/applications
2. Click **New Application** and give it a name
3. Go to the **Bot** tab and click **Add Bot**
4. Under the **Token** section, click **Copy** to copy your bot token

### 2. Clone the Repository

```bash
git clone https://github.com/yourusername/discord-bot-base-py.git
cd discord-bot-base-py
```

### 3. Install Dependencies

Using pip:

```bash
pip install -r requirements.txt
```

Or using Poetry:

```bash
poetry install
```

### 4. Configure Environment

```bash
cp .env.example .env
```

Edit `.env` and add your Discord bot token:

```
DISCORD_TOKEN=your_token_here
```

### 5. Configure the Bot

Edit `configs/bot.json` to customize:
- `token_env`: Environment variable name (default: `DISCORD_TOKEN`)
- `prefix`: Command prefix for text commands (default: `!`)
- `owners`: List of user IDs with bot owner permissions
- `debug_guilds`: Guild IDs for instant command sync during development

### 6. Run the Bot

```bash
python main.py
```

You should see a Rich-formatted banner and startup logs.

### 7. Invite the Bot

The bot will log its invite URL on startup. Visit that URL to add the bot to your server.

Alternatively, generate an invite URL:
- Client ID: Found in Discord Developer Portal > General Information
- Permissions: `8` (Administrator) or customize as needed

### 8. Verify It Works

Use `/ping` in your server to check latency and uptime.

Use `/help` to browse all available commands.

## Next Steps

- Read [ADDON_DEVELOPMENT.md](ADDON_DEVELOPMENT.md) to learn how to create addons
- Read [CONFIGURATION.md](CONFIGURATION.md) for detailed config options
- Read [COMMANDS.md](COMMANDS.md) for all built-in commands
