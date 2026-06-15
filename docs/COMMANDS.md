# Command Reference

## Built-in Commands (Core Addon)

### /ping

Check the bot's latency and uptime.

- **Usage:** `/ping`
- **Arguments:** None
- **Permission:** Everyone
- **Response:** Embed with latency (ms), uptime, and websocket status

### /info

Display bot statistics and system information.

- **Usage:** `/info`
- **Arguments:** None
- **Permission:** Everyone
- **Response:** Embed with version, guild count, user count, Python version, discord.py version, platform, memory usage, latency

### /help

Browse available commands and addons.

- **Usage:** `/help [addon]`
- **Arguments:**
  - `addon` (optional): Filter by addon name
- **Permission:** Everyone
- **Response:** Paginated embed listing commands by addon

## Economy Addon

### /balance

Check your coin balance.

- **Usage:** `/balance [user]`
- **Arguments:**
  - `user` (optional): Target user (defaults to yourself)
- **Permission:** Everyone

### /daily

Claim your daily coin reward.

- **Usage:** `/daily`
- **Arguments:** None
- **Permission:** Everyone
- **Cooldown:** 24 hours per user

### /pay

Send coins to another user.

- **Usage:** `/pay <user> <amount>`
- **Arguments:**
  - `user` (required): The recipient
  - `amount` (required): Number of coins to send
- **Permission:** Everyone

### /leaderboard

Show the top coin holders in the server.

- **Usage:** `/leaderboard`
- **Arguments:** None
- **Permission:** Everyone
- **Response:** Top 10 users ranked by coins

## Moderation Addon

### /ban

Ban a user from the server.

- **Usage:** `/ban <user> [reason]`
- **Arguments:**
  - `user` (required): The user to ban
  - `reason` (optional): Ban reason
- **Permission:** Administrator

### /kick

Kick a member from the server.

- **Usage:** `/kick <member> [reason]`
- **Arguments:**
  - `member` (required): The member to kick
  - `reason` (optional): Kick reason
- **Permission:** Moderator

### /mute

Timeout a member.

- **Usage:** `/mute <member> [duration] [reason]`
- **Arguments:**
  - `member` (required): The member to mute
  - `duration` (optional): Timeout duration (e.g. `10m`, `1h`, `1d`) — default `10m`
  - `reason` (optional): Mute reason
- **Permission:** Moderator

### /warn

Warn a member and log the warning.

- **Usage:** `/warn <member> [reason]`
- **Arguments:**
  - `member` (required): The member to warn
  - `reason` (optional): Warning reason
- **Permission:** Moderator

### /purge

Bulk delete messages in a channel.

- **Usage:** `/purge <amount>`
- **Arguments:**
  - `amount` (required): Number of messages to delete (1-100)
- **Permission:** Moderator
- **Note:** Response is ephemeral

## Fun Addon

### /roll

Roll a dice with custom sides.

- **Usage:** `/roll [sides] [count]`
- **Arguments:**
  - `sides` (optional): Number of sides per die (default: 6)
  - `count` (optional): Number of dice to roll (default: 1, max: 20)
- **Permission:** Everyone

### /8ball

Ask the magic 8-ball a question.

- **Usage:** `/8ball <question>`
- **Arguments:**
  - `question` (required): Your question
- **Permission:** Everyone

### /meme

Get a random text meme.

- **Usage:** `/meme`
- **Arguments:** None
- **Permission:** Everyone
