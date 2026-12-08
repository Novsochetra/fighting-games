"""The far canopy plates of the tier zones and the rides were Krea's candy-pale round trees (white,
peach, orange, sage): another style from the road's painted forest (the reviewer's ride fix 8).
This folds the game's own exported plates into the forest's greens: every crown keeps its light
and its haze, only its hue goes to olive and sage.
Reads `assets/backdrops/koh-ker/<name>.png`, writes `out/sheets/<name>.png` (same size).
"""
import colorsys
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parents[3] / 'apps/web/games/steel-and-dust/assets/backdrops/koh-ker'
SHEETS = HERE.parent / 'out/sheets'
NAMES = ('tiers-canopy', 'upper-canopy', 'summit-canopy')
# the leaf ramp's hues, olive to sage, and how much colour a hazed far crown may keep
OLIVE, SAGE = 72 / 360, 105 / 360


def folded(colour):
    red, green, blue = (channel / 255 for channel in colour)
    hue, saturation, value = colorsys.rgb_to_hsv(red, green, blue)
    if OLIVE <= hue <= 150 / 360 and saturation > 0.12:
        return colour
    # warm and white crowns turn olive, cool ones sage; a white crown stays the lightest
    hue = OLIVE + 0.02 if hue < OLIVE or hue > 0.8 else SAGE
    saturation = min(0.34, max(0.16, saturation * 0.6))
    value = value * (0.9 if saturation < 0.2 else 0.95)

    return tuple(round(channel * 255) for channel in colorsys.hsv_to_rgb(hue, saturation, value))


def fold(image):
    values = np.asarray(image.convert('RGBA')).copy()
    solid = values[..., 3] > 0
    colours, inverse = np.unique(values[solid][:, :3], axis=0, return_inverse=True)
    mapped = np.array([folded(tuple(int(channel) for channel in colour)) for colour in colours], dtype=np.uint8)
    values[solid, :3] = mapped[inverse.ravel()]

    return Image.fromarray(values, 'RGBA')


def main():
    SHEETS.mkdir(parents=True, exist_ok=True)
    for name in NAMES:
        source = ASSETS / f'{name}.png'
        if not source.exists():
            print('missing', name)
            continue
        out = fold(Image.open(source))
        out.save(SHEETS / f'{name}.png')
        print(name, out.size)


if __name__ == '__main__':
    main()
