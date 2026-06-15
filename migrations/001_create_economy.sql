CREATE TABLE IF NOT EXISTS economy (
    user_id INTEGER NOT NULL,
    guild_id INTEGER NOT NULL,
    coins INTEGER DEFAULT 0,
    last_daily TEXT,
    PRIMARY KEY (user_id, guild_id)
);
