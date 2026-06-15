from __future__ import annotations

import re
from datetime import datetime, timedelta, timezone
from typing import Any, Optional


def format_time(dt: Optional[datetime] = None, fmt: str = "%Y-%m-%d %H:%M:%S UTC") -> str:
    if dt is None:
        dt = datetime.now(timezone.utc)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.strftime(fmt)


def truncate(text: str, max_length: int = 100, suffix: str = "...") -> str:
    if len(text) <= max_length:
        return text
    return text[: max_length - len(suffix)] + suffix


def paginate(items: list[Any], page_size: int = 10) -> list[list[Any]]:
    return [items[i : i + page_size] for i in range(0, len(items), page_size)]


_DURATION_REGEX = re.compile(
    r"^(?:(\d+)\s*d(?:ays?)?)?\s*"
    r"(?:(\d+)\s*h(?:ours?)?)?\s*"
    r"(?:(\d+)\s*m(?:in(?:utes?)?)?)?\s*"
    r"(?:(\d+)\s*s(?:ec(?:onds?)?)?)?\s*$",
    re.IGNORECASE,
)


def parse_duration(duration_str: str) -> Optional[timedelta]:
    match = _DURATION_REGEX.match(duration_str.strip())
    if not match:
        return None
    days = int(match.group(1) or 0)
    hours = int(match.group(2) or 0)
    minutes = int(match.group(3) or 0)
    seconds = int(match.group(4) or 0)
    if days == 0 and hours == 0 and minutes == 0 and seconds == 0:
        return None
    return timedelta(days=days, hours=hours, minutes=minutes, seconds=seconds)
