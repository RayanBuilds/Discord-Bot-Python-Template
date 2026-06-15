# API Reference

## BotClient

Extends `commands.Bot`. Main bot client.

### Attributes

| Attribute | Type | Description |
|-----------|------|-------------|
| `config` | dict | Loaded `bot.json` config |
| `emojis_config` | dict | Loaded `emojis.json` config |
| `colors` | dict | Loaded `colors.json` config |
| `logger` | Logger | Rich logger instance |
| `db` | DBManager | Database manager |
| `addons_loaded` | list | List of loaded addon manifests |
| `cooldown_manager` | CooldownManager | Cooldown tracking |
| `_config_loader` | ConfigLoader | Internal config loader |
| `_addon_loader` | AddonLoader | Internal addon loader |

### Methods

#### `__init__()`

Initializes the bot with default intents (message_content, members, guilds).

#### `setup_hook()`

Async initialization: loads configs, connects DB, registers error handler, loads addons, syncs commands.

#### `on_ready()`

Logs guild count, user count, loaded addons, invite URL. Sets bot presence.

#### `close()`

Logs shutdown message, closes database, closes bot.

## ConfigLoader

### Methods

#### `load(filename) -> dict`

Reads JSON config, validates with Pydantic model, caches and returns.

#### `reload(filename) -> dict`

Clears cache and re-loads a config file.

#### `get(key, default=None) -> Any`

Dot-notation access: `get("bot.prefix")` returns the prefix.

#### `validate_all()`

Checks all required config files exist, raises `ConfigError` with details if not.

## EmbedBuilder

### Constructor

```python
EmbedBuilder(bot)
```

### Preset Methods

Each sets color and prepends emoji to title.

```python
.success(title)     # Green + ✅
.error(title)       # Red + ❌
.warning(title)     # Orange + ⚠️
.info(title)        # Blue + ℹ️
.loading(title)     # Grey + ⏳
```

### Chain Methods

All return `self` for method chaining.

| Method | Signature | Description |
|--------|-----------|-------------|
| `description` | `(text: str)` | Set description |
| `add_field` | `(name: str, value: str, inline: bool)` | Add a field |
| `footer` | `(text: str, icon_url: str \| None)` | Set footer |
| `thumbnail` | `(url: str)` | Set thumbnail |
| `image` | `(url: str)` | Set image |
| `timestamp` | `()` | Add current UTC timestamp |

### Build

```python
.build() -> discord.Embed
```

Adds auto-footer with bot name and version, returns the embed.

## PermissionLevel

Enum in `utils.permissions`.

| Value | Name | Check |
|-------|------|-------|
| `0` | `EVERYONE` | Always true |
| `1` | `MODERATOR` | Role IDs in permissions.json, or `manage_messages` |
| `2` | `ADMINISTRATOR` | `manage_guild` permission |
| `3` | `GUILD_OWNER` | User is guild owner |
| `4` | `BOT_OWNER` | User ID in `bot.json` owners list |

### Functions

#### `check_permission(interaction, level) -> bool`

Checks if the interaction user has the required permission level.

#### `@require_permission(level)`

Decorator for app commands. Sends error embed on failure.

## DBManager

### Methods

| Method | Signature | Description |
|--------|-----------|-------------|
| `connect` | `() -> None` | Open connection, run migrations |
| `execute` | `(sql: str, params: tuple) -> None` | Execute write query |
| `fetchone` | `(sql: str, params: tuple) -> dict \| None` | Fetch single row |
| `fetchall` | `(sql: str, params: tuple) -> list[dict]` | Fetch all rows |
| `close` | `() -> None` | Close connection |

## Logger

### `get_logger(name) -> Logger`

Returns a Rich-formatted logger with both console and rotating file handlers.

Console format: `[HH:MM:SS] [LEVEL] [name] message`

File handler: `logs/bot.log`, 10MB max, 5 backups.

### `success_log(logger, message)`

Log at custom SUCCESS level (green).

## CooldownManager

### Methods

| Method | Signature | Description |
|--------|-----------|-------------|
| `check_user` | `(user_id, command, seconds) -> bool` | Check if user cooldown expired |
| `set_user` | `(user_id, command)` | Set user cooldown |
| `get_user_remaining` | `(user_id, command, seconds) -> float` | Get remaining cooldown time |
| `check_guild` | `(guild_id, command, seconds) -> bool` | Check if guild cooldown expired |
| `set_guild` | `(guild_id, command)` | Set guild cooldown |
| `get_guild_remaining` | `(guild_id, command, seconds) -> float` | Get remaining cooldown time |
| `check_command` | `(command, seconds) -> bool` | Check if global command cooldown expired |
| `set_command` | `(command)` | Set global command cooldown |
| `get_command_remaining` | `(command, seconds) -> float` | Get remaining cooldown time |
| `reset_user` | `(user_id, command?)` | Reset user cooldown(s) |
| `reset_guild` | `(guild_id, command?)` | Reset guild cooldown(s) |
| `reset_command` | `(command)` | Reset global command cooldown |
| `reset_all` | `()` | Reset all cooldowns |
