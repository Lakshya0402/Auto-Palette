import sys
from pathlib import Path

PROJECT_ROOT = Path(r"D:\Auto-pallete")
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from utils.color_utils import (
    calculate_luminance,
    calculate_saturation,
    rgb_to_hex,
    hex_to_rgb,
    color_distance
)

def score_label(score):

    if(score >= 80):
        return "Strong"
    if(score>=60):
        return "Good"
    if(score>=40):
        return "Average"

    return "Weak"

def contrast_ratio(hex1,hex2):

    rgb1 = hex_to_rgb(hex1)
    rgb2 = hex_to_rgb(hex2)

    lum1 = calculate_luminance(rgb1)
    lum2 = calculate_luminance(rgb2)

    lighter = max(lum1,lum2)
    darker = min(lum1,lum2)

    return (lighter + 0.05)/(darker + 0.05)

def text_readability(theme):

    contrast = contrast_ratio(theme["text"], theme["background"])

    if contrast >= 7:
        score = 100
    elif contrast >= 4.5:
        score = 85
    elif contrast >= 3:
        score = 60
    else:
        score = 30

    return score, round(contrast,2)                


def primary_score(theme):

    primary = hex_to_rgb(theme["primary"])

    luminance = calculate_luminance(primary)
    saturation = calculate_saturation(primary)

    saturation_score = min(saturation * 100,100)

    if 0.25 <= luminance <= 0.75:
        luminance_score = 100
    elif 0.15 <= luminance < 0.25 or 0.75 < luminance <= 0.9:
        luminance_score = 75
    else:
        luminance_score = 40

    score = saturation_score * 0.6 + luminance_score*0.4
    return round(score)           


def diversity(palette):
    if len(palette) < 2:
        return 0
    distances = []

    for i in range(len(palette)):
        for j in range(i+1,len(palette)):

            rgb1 = palette[i]["rgb"]
            rgb2 = palette[j]["rgb"]
            distances.append(color_distance(rgb1,rgb2))

    average_distance = sum(distances) / len(distances)

    score = min((average_distance / 255) * 100,100)

    return round(score)        


def score_theme(theme):

    bgd = calculate_luminance(hex_to_rgb(theme["background"]))
    surface = calculate_luminance(hex_to_rgb(theme["surface"]))
    text = calculate_luminance(hex_to_rgb(theme["text"]))
    border = calculate_luminance(hex_to_rgb(theme["border"]))

    score = 0
    if bgd >= 0.75:
        score += 30
    if surface >= 0.85:
        score += 30
    if text <= 0.35:
        score += 30

    if abs(bgd - border) >= 0.1:
        score += 20

    return score                


def total_score(theme,palette):

    readability,contrast = text_readability(theme)
    score_th = score_theme(theme)
    div = diversity(palette)
    primary = primary_score(theme)

    total = readability * 0.35 + div * 0.25 + score_th * 0.25 + primary * 0.15
    total = round(total)

    result = {
        "total" : total,
        "readability" : score_label(readability),
        "contrast" : score_label(contrast),
        "theme" : score_label(score_th),
        "diversity" : score_label(div),
        "primary" : score_label(primary),
        "details" : {
            "text_readability_score" : readability,
            "diversity_score" : div,
            "balance_score" : score_th,
            "primary_score" : primary
        }
    }

    return result
