"""Color conversion and measurement utilities."""

from __future__ import annotations

import colorsys
import math
from typing import Iterable


def _validate_channel(value: int) -> int:
    if not isinstance(value, int):
        raise TypeError("RGB channel values must be integers")
    if value < 0 or value > 255:
        raise ValueError("RGB channel values must be between 0 and 255")
    return value


def hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    """Convert a hex color string to an ``(r, g, b)`` tuple."""
    if not isinstance(hex_color, str):
        raise TypeError("hex_color must be a string")

    value = hex_color.strip().lstrip("#")
    if len(value) == 3:
        value = "".join(channel * 2 for channel in value)

    if len(value) != 6:
        raise ValueError("hex_color must be in #RGB, RGB, #RRGGBB, or RRGGBB format")

    try:
        return (
            int(value[0:2], 16),
            int(value[2:4], 16),
            int(value[4:6], 16),
        )
    except ValueError as exc:
        raise ValueError("hex_color contains non-hexadecimal characters") from exc


def rgb_to_hex(rgb: Iterable[int]) -> str:
    """Convert an RGB iterable to a ``#RRGGBB`` hex color string."""
    channels = tuple(rgb)
    if len(channels) != 3:
        raise ValueError("rgb must contain exactly three channel values")

    r, g, b = (_validate_channel(channel) for channel in channels)
    return f"#{r:02x}{g:02x}{b:02x}"


def calculate_luminance(rgb: Iterable[int] | str) -> float:
    """Calculate relative luminance for an RGB tuple or hex color."""
    channels = hex_to_rgb(rgb) if isinstance(rgb, str) else tuple(rgb)
    if len(channels) != 3:
        raise ValueError("rgb must contain exactly three channel values")

    normalized = []
    for channel in channels:
        value = _validate_channel(channel) / 255
        normalized.append(value / 12.92 if value <= 0.03928 else ((value + 0.055) / 1.055) ** 2.4)

    r, g, b = normalized
    return (0.2126 * r) + (0.7152 * g) + (0.0722 * b)


def calculate_saturation(rgb: Iterable[int] | str) -> float:
    """Calculate HSV saturation for an RGB tuple or hex color."""
    channels = hex_to_rgb(rgb) if isinstance(rgb, str) else tuple(rgb)
    if len(channels) != 3:
        raise ValueError("rgb must contain exactly three channel values")

    r, g, b = (_validate_channel(channel) / 255 for channel in channels)
    return colorsys.rgb_to_hsv(r, g, b)[1]


def color_distance(rgb1: Iterable[int] | str, rgb2: Iterable[int] | str) -> float:
    """Calculate Euclidean distance between two RGB or hex colors."""
    channels1 = hex_to_rgb(rgb1) if isinstance(rgb1, str) else tuple(rgb1)
    channels2 = hex_to_rgb(rgb2) if isinstance(rgb2, str) else tuple(rgb2)

    if len(channels1) != 3 or len(channels2) != 3:
        raise ValueError("both colors must contain exactly three channel values")

    r1, g1, b1 = (_validate_channel(channel) for channel in channels1)
    r2, g2, b2 = (_validate_channel(channel) for channel in channels2)
    return math.sqrt((r1 - r2) ** 2 + (g1 - g2) ** 2 + (b1 - b2) ** 2)
