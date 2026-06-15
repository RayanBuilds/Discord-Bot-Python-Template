import json
import os
from pathlib import Path
from typing import Any, Optional

import aiosqlite


class DBManager:
    def __init__(self, config: Optional[dict[str, Any]] = None) -> None:
        self._config = config or {}
        self._conn: Optional[aiosqlite.Connection] = None
        self._db_path: str = ""

    async def connect(self) -> None:
        db_type = self._config.get("type", "sqlite")
        if db_type != "sqlite":
            raise NotImplementedError(f"Database type '{db_type}' is not yet supported. Only 'sqlite' is supported.")
        db_path = self._config.get("path", "data/bot.db")
        self._db_path = db_path
        db_dir = os.path.dirname(db_path)
        if db_dir:
            os.makedirs(db_dir, exist_ok=True)
        self._conn = await aiosqlite.connect(db_path)
        self._conn.row_factory = aiosqlite.Row
        await self._conn.execute("PRAGMA journal_mode=WAL")
        await self._run_migrations()

    async def _run_migrations(self) -> None:
        migrations_dir = Path("migrations")
        if not migrations_dir.exists():
            return

        await self.execute(
            """CREATE TABLE IF NOT EXISTS _migrations (
                name TEXT PRIMARY KEY,
                applied_at TEXT DEFAULT (datetime('now'))
            )"""
        )

        migration_files = sorted(migrations_dir.glob("*.sql"))
        for migration_file in migration_files:
            row = await self.fetchone(
                "SELECT name FROM _migrations WHERE name = ?", (migration_file.name,)
            )
            if row is None:
                sql = migration_file.read_text(encoding="utf-8")
                await self.execute(sql)
                await self.execute(
                    "INSERT INTO _migrations (name) VALUES (?)", (migration_file.name,)
                )

    async def execute(self, sql: str, params: tuple[Any, ...] = ()) -> None:
        if self._conn is None:
            raise RuntimeError("Database not connected. Call connect() first.")
        await self._conn.execute(sql, params)
        await self._conn.commit()

    async def fetchone(self, sql: str, params: tuple[Any, ...] = ()) -> Optional[dict[str, Any]]:
        if self._conn is None:
            raise RuntimeError("Database not connected. Call connect() first.")
        cursor = await self._conn.execute(sql, params)
        row = await cursor.fetchone()
        if row is None:
            return None
        return dict(row)

    async def fetchall(self, sql: str, params: tuple[Any, ...] = ()) -> list[dict[str, Any]]:
        if self._conn is None:
            raise RuntimeError("Database not connected. Call connect() first.")
        cursor = await self._conn.execute(sql, params)
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]

    async def close(self) -> None:
        if self._conn is not None:
            await self._conn.close()
            self._conn = None
