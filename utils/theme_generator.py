import sys
from pathlib import Path

PROJECT_ROOT = Path(r"D:\Auto-pallete")
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


from utils.color_utils import (
    calculate_luminance,
    calculate_saturation,
    hex_to_rgb,
    rgb_to_hex
)


def mix_color(rgb1,rgb2,weight = 0.5):

    mixed = (
        int(rgb1[0] * weight + rgb2[0] * (1-weight)),
        int(rgb1[1] * weight + rgb2[1] * (1-weight)),
        int(rgb1[2] * weight + rgb2[2] * (1-weight))
    )

    return mixed


def lightest_color(palette):
    return max(
        palette,
        key = lambda color : calculate_luminance(color["rgb"])
        )


def darkest_color(palette):
    return min(
        palette,
        key = lambda color : calculate_luminance(color["rgb"])
    )


def most_saturated(palette,exclude_hex = None):
    exclude_hex = exclude_hex or set()
    candidates = [
        color for color in palette
        if color["hex"] not in exclude_hex 
    ]

    if not candidates:
        candidates = palette

    return max(
        candidates,
        key = lambda color : calculate_saturation(color["rgb"])
    )    


def accent_color(palette,exclude_hex):
    candidates = [
        color for color in palette
        if color["hex"] not in exclude_hex
    ]

    if not candidates:
        candidates = palette

    return max(
        candidates,
        key = lambda color : (
            calculate_saturation(color["rgb"]),
            calculate_luminance(color["rgb"])
        )
       )    


def generate(palette):

    white = (255,255,255)
    black = (17,24,39)

    lightest = lightest_color(palette)
    darkest = darkest_color(palette)

    bgd = mix_color(lightest["rgb"],white,weight = 0.35)
    text = darkest["rgb"]
    surface = white

    primary = most_saturated(palette, exclude_hex = {lightest["hex"], darkest["hex"]})

    accent = accent_color(palette, exclude_hex = {primary["hex"]})

    sec_text = mix_color(text, bgd, weight = 0.55)
    border = mix_color(bgd,black,weight = 0.88)

    theme = {
        "background" : rgb_to_hex(bgd),
        "surface" : rgb_to_hex(surface),
        "text" : rgb_to_hex(text),
        "muted" : rgb_to_hex(sec_text),
        "primary" : primary["hex"],
        "accent" : accent["hex"],
        "border" : rgb_to_hex(border)
    }

    return theme
