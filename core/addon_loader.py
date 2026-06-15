from __future__ import annotations

import json
import logging
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Optional

from utils.logger import get_logger, success_log


@dataclass
class AddonManifest:
    name: str
    id: str
    version: str
    description: str = ""
    author: str = ""
    requires: list[str] = field(default_factory=list)
    min_discord_py: str = "2.3.0"
    enabled: bool = True


class AddonLoader:
    def __init__(self, bot: Any) -> None:
        self.bot = bot
        self._addons_dir = Path("addons")
        self._addons_config_path = Path("configs/addons.json")
        self._logger: logging.Logger = get_logger("AddonLoader")
        self._manifests: dict[str, AddonManifest] = {}
        self._loaded: dict[str, AddonManifest] = {}
        self._addons_config: dict[str, list[str]] = {"enabled": ["core"], "disabled": []}

    def _load_addons_config(self) -> dict[str, list[str]]:
        if self._addons_config_path.exists():
            with open(self._addons_config_path, "r", encoding="utf-8") as f:
                return json.load(f)
        return {"enabled": ["core"], "disabled": []}

    def _discover_addons(self) -> list[AddonManifest]:
        manifests: list[AddonManifest] = []
        if not self._addons_dir.exists():
            return manifests
        for folder in self._addons_dir.iterdir():
            if not folder.is_dir():
                continue
            addon_json_path = folder / "addon.json"
            if not addon_json_path.exists():
                continue
            try:
                with open(addon_json_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                manifest = AddonManifest(
                    name=data.get("name", folder.name),
                    id=data.get("id", folder.name),
                    version=data.get("version", "0.0.0"),
                    description=data.get("description", ""),
                    author=data.get("author", ""),
                    requires=data.get("requires", []),
                    min_discord_py=data.get("min_discord_py", "2.3.0"),
                    enabled=data.get("enabled", True),
                )
                manifests.append(manifest)
            except (json.JSONDecodeError, KeyError) as e:
                self._logger.error(f"Failed to parse addon.json in {folder.name}: {e}")
        return manifests

    def _resolve_load_order(self, manifests: list[AddonManifest]) -> list[AddonManifest]:
        manifest_map = {m.id: m for m in manifests}
        visited: set[str] = set()
        result: list[AddonManifest] = []

        def visit(addon_id: str, path: set[str]) -> None:
            if addon_id in visited:
                return
            if addon_id in path:
                raise ValueError(f"Circular dependency detected: {addon_id}")
            manifest = manifest_map.get(addon_id)
            if manifest is None:
                self._logger.warning(f"Dependency '{addon_id}' not found, skipping")
                return
            path.add(addon_id)
            for dep in manifest.requires:
                visit(dep, path)
            path.remove(addon_id)
            visited.add(addon_id)
            result.append(manifest)

        for m in manifests:
            if m.id not in visited:
                visit(m.id, set())

        return result

    async def load_all(self) -> list[AddonManifest]:
        self._addons_config = self._load_addons_config()
        enabled_ids = set(self._addons_config.get("enabled", []))
        disabled_ids = set(self._addons_config.get("disabled", []))

        discovered = self._discover_addons()
        filtered = [
            m for m in discovered
            if (m.id in enabled_ids or m.id not in (set(d.id for d in discovered) - enabled_ids))
            and m.id not in disabled_ids
            and m.enabled
        ]

        ordered = self._resolve_load_order(filtered)
        loaded: list[AddonManifest] = []
        for manifest in ordered:
            try:
                await self._load_addon(manifest)
                loaded.append(manifest)
                self._loaded[manifest.id] = manifest
            except Exception as e:
                self._logger.error(f"Failed to load addon '{manifest.id}': {e}")
        self._manifests = {m.id: m for m in discovered}
        bot_addons = getattr(self.bot, "addons_loaded", [])
        if isinstance(bot_addons, list):
            bot_addons.clear()
            bot_addons.extend(loaded)
        return loaded

    async def _load_addon(self, manifest: AddonManifest) -> None:
        addon_path = self._addons_dir / manifest.id

        commands_path = addon_path / "commands"
        if commands_path.exists():
            for file in sorted(commands_path.glob("*.py")):
                if file.name == "__init__.py":
                    continue
                module_name = f"addons.{manifest.id}.commands.{file.stem}"
                if module_name in sys.modules:
                    module = sys.modules[module_name]
                else:
                    import importlib.util
                    spec = importlib.util.spec_from_file_location(module_name, file)
                    if spec is None or spec.loader is None:
                        continue
                    module = importlib.util.module_from_spec(spec)
                    sys.modules[module_name] = module
                    spec.loader.exec_module(module)
                if hasattr(module, "setup"):
                    await module.setup(self.bot)

        events_path = addon_path / "events"
        if events_path.exists():
            for file in sorted(events_path.glob("*.py")):
                if file.name == "__init__.py":
                    continue
                module_name = f"addons.{manifest.id}.events.{file.stem}"
                if module_name in sys.modules:
                    module = sys.modules[module_name]
                else:
                    import importlib.util
                    spec = importlib.util.spec_from_file_location(module_name, file)
                    if spec is None or spec.loader is None:
                        continue
                    module = importlib.util.module_from_spec(spec)
                    sys.modules[module_name] = module
                    spec.loader.exec_module(module)
                if hasattr(module, "setup"):
                    await module.setup(self.bot)

        cmd_count = len(list((addon_path / "commands").glob("*.py"))) - 1 if (addon_path / "commands").exists() else 0
        evt_count = len(list((addon_path / "events").glob("*.py"))) - 1 if (addon_path / "events").exists() else 0
        if cmd_count < 0:
            cmd_count = 0
        if evt_count < 0:
            evt_count = 0
        success_log(
            self._logger,
            f"Loaded: {manifest.name} v{manifest.version} ({cmd_count} commands, {evt_count} events)",
        )

    async def reload_addon(self, name: str) -> bool:
        if name in self._loaded:
            await self.unload_addon(name)
        manifest = self._manifests.get(name)
        if manifest is None:
            manifest_map = {m.id: m for m in self._discover_addons()}
            manifest = manifest_map.get(name)
        if manifest is None:
            self._logger.error(f"Addon '{name}' not found for reload")
            return False
        try:
            await self._load_addon(manifest)
            self._loaded[name] = manifest
            self._logger.info(f"Reloaded addon: {name}")
            return True
        except Exception as e:
            self._logger.error(f"Failed to reload addon '{name}': {e}")
            return False

    async def unload_addon(self, name: str) -> bool:
        manifest = self._loaded.pop(name, None)
        if manifest is None:
            return False
        addon_path = self._addons_dir / name
        commands_path = addon_path / "commands"
        if commands_path.exists():
            for file in commands_path.glob("*.py"):
                if file.name == "__init__.py":
                    continue
                cog_name = f"{file.stem.title().replace('_', '')}"
                cog = self.bot.get_cog(cog_name)
                if cog:
                    await self.bot.remove_cog(cog_name)
        self._logger.info(f"Unloaded addon: {name}")
        return True

    def list_addons(self) -> list[dict[str, Any]]:
        result = []
        for m_id, manifest in self._manifests.items():
            result.append({
                "id": m_id,
                "name": manifest.name,
                "version": manifest.version,
                "description": manifest.description,
                "author": manifest.author,
                "loaded": m_id in self._loaded,
            })
        return result
