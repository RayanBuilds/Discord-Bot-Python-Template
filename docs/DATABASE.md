# Database Guide

## DBManager API

The `DBManager` provides an async interface to the database.

### Methods

#### `connect()`

Opens the database connection and runs pending migrations.

```python
await db.connect()
```

#### `execute(sql, params)`

Execute a write query.

```python
await db.execute(
    "INSERT INTO users (user_id, name) VALUES (?, ?)",
    (user_id, name),
)
```

#### `fetchone(sql, params)`

Fetch a single row as a dictionary, or `None`.

```python
user = await db.fetchone("SELECT * FROM users WHERE user_id = ?", (user_id,))
if user:
    print(user["name"], user["coins"])
```

#### `fetchall(sql, params)`

Fetch all matching rows as a list of dictionaries.

```python
rows = await db.fetchall(
    "SELECT * FROM economy WHERE guild_id = ? ORDER BY coins DESC LIMIT 10",
    (guild_id,),
)
```

#### `close()`

Close the database connection.

```python
await db.close()
```

## Writing Schema Migrations

Create `.sql` files in the `migrations/` directory. They run in alphabetical order.

Example `migrations/001_create_economy.sql`:

```sql
CREATE TABLE IF NOT EXISTS economy (
    user_id INTEGER NOT NULL,
    guild_id INTEGER NOT NULL,
    coins INTEGER DEFAULT 0,
    last_daily TEXT,
    PRIMARY KEY (user_id, guild_id)
);
```

Example `migrations/002_create_warnings.sql`:

```sql
CREATE TABLE IF NOT EXISTS warnings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    guild_id INTEGER NOT NULL,
    moderator_id INTEGER NOT NULL,
    reason TEXT DEFAULT '',
    created_at TEXT DEFAULT (datetime('now'))
);
```

Migrations are tracked in the `_migrations` table and only run once.

## Switching Database Backends

Edit `configs/database.json`:

```json
{
  "type": "sqlite",
  "path": "data/bot.db",
  "pool_size": 5
}
```

Currently only `sqlite` is supported. The framework is designed to be swappable — the `type` field is reserved for future support of `mongodb` and `postgres`.

## Patterns

### Upsert Pattern

```python
existing = await db.fetchone(
    "SELECT user_id FROM economy WHERE user_id = ? AND guild_id = ?",
    (user_id, guild_id),
)
if existing:
    await db.execute(
        "UPDATE economy SET coins = coins + ? WHERE user_id = ? AND guild_id = ?",
        (amount, user_id, guild_id),
    )
else:
    await db.execute(
        "INSERT INTO economy (user_id, guild_id, coins) VALUES (?, ?, ?)",
        (user_id, guild_id, amount),
    )
```

### Batch Pattern

```python
for user_id, coins in updates:
    await db.execute(
        "UPDATE economy SET coins = ? WHERE user_id = ?",
        (coins, user_id),
    )
```
