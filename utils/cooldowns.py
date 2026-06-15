import time
from collections import defaultdict
from typing import Any, Optional


class CooldownManager:
    def __init__(self) -> None:
        self._user_cooldowns: dict[int, dict[str, float]] = defaultdict(dict)
        self._guild_cooldowns: dict[int, dict[str, float]] = defaultdict(dict)
        self._command_cooldowns: dict[str, float] = {}

    def check_user(self, user_id: int, command: str, cooldown_seconds: float) -> bool:
        last_used = self._user_cooldowns[user_id].get(command, 0.0)
        return (time.time() - last_used) >= cooldown_seconds

    def set_user(self, user_id: int, command: str) -> None:
        self._user_cooldowns[user_id][command] = time.time()

    def get_user_remaining(self, user_id: int, command: str, cooldown_seconds: float) -> float:
        last_used = self._user_cooldowns[user_id].get(command, 0.0)
        elapsed = time.time() - last_used
        return max(0.0, cooldown_seconds - elapsed)

    def check_guild(self, guild_id: int, command: str, cooldown_seconds: float) -> bool:
        last_used = self._guild_cooldowns[guild_id].get(command, 0.0)
        return (time.time() - last_used) >= cooldown_seconds

    def set_guild(self, guild_id: int, command: str) -> None:
        self._guild_cooldowns[guild_id][command] = time.time()

    def get_guild_remaining(self, guild_id: int, command: str, cooldown_seconds: float) -> float:
        last_used = self._guild_cooldowns[guild_id].get(command, 0.0)
        elapsed = time.time() - last_used
        return max(0.0, cooldown_seconds - elapsed)

    def check_command(self, command: str, cooldown_seconds: float) -> bool:
        last_used = self._command_cooldowns.get(command, 0.0)
        return (time.time() - last_used) >= cooldown_seconds

    def set_command(self, command: str) -> None:
        self._command_cooldowns[command] = time.time()

    def get_command_remaining(self, command: str, cooldown_seconds: float) -> float:
        last_used = self._command_cooldowns.get(command, 0.0)
        elapsed = time.time() - last_used
        return max(0.0, cooldown_seconds - elapsed)

    def reset_user(self, user_id: int, command: Optional[str] = None) -> None:
        if command:
            self._user_cooldowns[user_id].pop(command, None)
        else:
            self._user_cooldowns[user_id].clear()

    def reset_guild(self, guild_id: int, command: Optional[str] = None) -> None:
        if command:
            self._guild_cooldowns[guild_id].pop(command, None)
        else:
            self._guild_cooldowns[guild_id].clear()

    def reset_command(self, command: str) -> None:
        self._command_cooldowns.pop(command, None)

    def reset_all(self) -> None:
        self._user_cooldowns.clear()
        self._guild_cooldowns.clear()
        self._command_cooldowns.clear()
