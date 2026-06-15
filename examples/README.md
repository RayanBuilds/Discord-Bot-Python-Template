# Example Addons

These addons demonstrate the framework's capabilities. They are disabled by default.

## Enable an Example Addon

Edit `configs/addons.json`:

```json
{
  "enabled": ["core", "economy"],
  "disabled": []
}
```

Then restart the bot or use `/reload economy`.

## Available Examples

| Addon | Description | Commands | Permissions |
|-------|-------------|----------|-------------|
| **economy** | Coin system with balance, daily, pay, leaderboard | `/balance`, `/daily`, `/pay`, `/leaderboard` | Everyone |
| **moderation** | Server moderation tools | `/ban`, `/kick`, `/mute`, `/warn`, `/purge` | Moderator+ |
| **fun** | Entertainment commands | `/roll`, `/8ball`, `/meme` | Everyone |
