import json
import os
from pathlib import Path
from typing import Any

from pydantic import BaseModel, Field


class BotConfig(BaseModel):
    token_env: str = "DISCORD_TOKEN"
    prefix: str = "!"
    status: dict[str, str] = Field(default_factory=lambda: {"type": "watching", "text": "{guilds} servers | {prefix}help"})
    owners: list[int] = Field(default_factory=list)
    version: str = "1.0.0"
    invite_permissions: int = 8
    sync_commands: bool = True
    debug_guilds: list[int] = Field(default_factory=list)
    debug: bool = False


class EmojiConfig(BaseModel):
    success: str = "✅"
    error: str = "❌"
    warning: str = "⚠️"
    loading: str = "⏳"
    info: str = "ℹ️"
    coin: str = "🪙"
    star: str = "⭐"
    arrow_right: str = "→"
    bullet: str = "•"
    separator: str = "│"
    custom: dict[str, str] = Field(default_factory=dict)


class ColorConfig(BaseModel):
    success: str = "#2ECC71"
    error: str = "#E74C3C"
    warning: str = "#F39C12"
    info: str = "#3498DB"
    primary: str = "#5865F2"
    secondary: str = "#99AAB5"
    loading: str = "#95A5A6"


class DatabaseConfig(BaseModel):
    type: str = "sqlite"
    path: str = "data/bot.db"
    pool_size: int = 5


class ConfigError(Exception):
    pass


class ConfigLoader:
    def __init__(self, configs_dir: str = "./configs") -> None:
        self.configs_dir = Path(configs_dir)
        self._cache: dict[str, dict[str, Any]] = {}

    def _read_json(self, filename: str) -> dict[str, Any]:
        filepath = self.configs_dir / filename
        if not filepath.exists():
            raise ConfigError(f"Config file not found: {filepath}")
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)

    def load(self, filename: str) -> dict[str, Any]:
        if filename in self._cache:
            return self._cache[filename]
        data = self._read_json(filename)
        name = filename.replace(".json", "")
        if name == "bot":
            BotConfig(**data)
        elif name == "emojis":
            EmojiConfig(**data)
        elif name == "colors":
            ColorConfig(**data)
        elif name == "database":
            DatabaseConfig(**data)
        self._cache[filename] = data
        return data

    def reload(self, filename: str) -> dict[str, Any]:
        self._cache.pop(filename, None)
        return self.load(filename)

    def get(self, key: str, default: Any = None) -> Any:
        parts = key.split(".")
        filename = f"{parts[0]}.json"
        try:
            data = self.load(filename)
        except ConfigError:
            return default
        current = data
        for part in parts[1:]:
            if isinstance(current, dict):
                current = current.get(part)
            else:
                return default
            if current is None:
                return default
        return current

    def validate_all(self) -> None:
        required = ["bot.json", "emojis.json", "colors.json", "permissions.json", "database.json", "addons.json"]
        missing = []
        for filename in required:
            filepath = self.configs_dir / filename
            if not filepath.exists():
                missing.append(filename)
        if missing:
            raise ConfigError(f"Missing required config files: {', '.join(missing)}")
        for filename in required:
            try:
                self.load(filename)
            except Exception as e:
                raise ConfigError(f"Invalid config file {filename}: {e}")
