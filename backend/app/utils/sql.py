"""SQL helper utilities."""
from __future__ import annotations


def escape_like(value: str, escape_char: str = "\\") -> str:
    """Escape SQL LIKE/ILIKE wildcard characters (%, _, and escape char)."""
    return (
        value.replace(escape_char, escape_char + escape_char)
        .replace("%", f"{escape_char}%")
        .replace("_", f"{escape_char}_")
    )
