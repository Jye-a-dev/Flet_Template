"""Safe style merging helpers for Flet Controls."""

from typing import Any


def merge_styles(*style_dicts: dict[str, Any] | None) -> dict[str, Any]:
    """Merge multiple style dictionaries, ignoring `None` values."""
    merged: dict[str, Any] = {}
    for style in style_dicts:
        if not style:
            continue
        for key, value in style.items():
            if value is not None:
                merged[key] = value
    return merged
