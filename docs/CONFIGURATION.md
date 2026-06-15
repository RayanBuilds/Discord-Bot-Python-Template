# Configuration Reference

## bot.json

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `token_env` | string | `"DISCORD_TOKEN"` | Environment variable name for the bot token |
| `prefix` | string | `"!"` | Prefix for text commands |
| `status.type` | string | `"watching"` | Activity type: `playing`, `watching`, `listening`, `competing` |
| `status.text` | string | `"{guilds} servers \| {prefix}help"` | Status text with `{guilds}`, `{prefix}`, `{users}` placeholders |
| `owners` | array | `[]` | List of user IDs with bot owner permissions |
| `version` | string | `"1.0.0"` | Bot version displayed in embeds |
| `invite_permissions` | int | `8` | Permission integer for invite URL |
| `sync_commands` | bool | `true` | Whether to sync slash commands on startup |
| `debug_guilds` | array | `[]` | Guild IDs for instant command sync (empty = global) |
| `debug` | bool | `false` | Enable debug mode |

## emojis.json

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `success` | string | `"✅"` | Success emoji |
| `error` | string | `"❌"` | Error emoji |
| `warning` | string | `"⚠️"` | Warning emoji |
| `loading` | string | `"⏳"` | Loading emoji |
| `info` | string | `"ℹ️"` | Info emoji |
| `coin` | string | `"🪙"` | Coin emoji |
| `star` | string | `"⭐"` | Star emoji |
| `arrow_right` | string | `"→"` | Right arrow |
| `bullet` | string | `"•"` | Bullet point |
| `separator` | string | `"│"` | Separator |
| `custom` | object | `{}` | Custom emoji key-value pairs |

## colors.json

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `success` | string | `"#2ECC71"` | Green |
| `error` | string | `"#E74C3C"` | Red |
| `warning` | string | `"#F39C12"` | Orange |
| `info` | string | `"#3498DB"` | Blue |
| `primary` | string | `"#5865F2"` | Discord Blurple |
| `secondary` | string | `"#99AAB5"` | Grey |
| `loading` | string | `"#95A5A6"` | Grey |

## permissions.json

```json
{
  "guild_id": {
    "moderator": [role_id_1, role_id_2],
    "administrator": [role_id_3]
  }
}
```

If no roles are configured, `MODERATOR` falls back to `manage_messages` permission and `ADMINISTRATOR` falls back to `manage_guild` permission.

## database.json

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `type` | string | `"sqlite"` | Database type (sqlite only currently) |
| `path` | string | `"data/bot.db"` | Path to database file |
| `pool_size` | int | `5` | Connection pool size (reserved for future use) |

## addons.json

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `enabled` | array | `["core"]` | List of enabled addon IDs |
| `disabled` | array | `[]` | List of explicitly disabled addon IDs |

## addon.json (Addon Manifest)

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `name` | string | - | Human-readable addon name |
| `id` | string | - | Unique identifier (must match folder name) |
| `version` | string | `"1.0.0"` | Semver version |
| `description` | string | `""` | Short description |
| `author` | string | `""` | Creator name |
| `requires` | array | `[]` | Addon IDs this addon depends on |
| `min_discord_py` | string | `"2.3.0"` | Minimum discord.py version |
| `enabled` | bool | `true` | Whether to load this addon |
