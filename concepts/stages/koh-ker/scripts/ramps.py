"""The Koh Ker build spec's palette ramps (0.4), and the folds that lean a picture toward them.

Every exported file is folded toward these, so the paintings of many Krea sheets sit in one light:
each colour moves part of the way to its nearest ramp colour; any saturated green (the hero's own
colour) turns to the leaf ramp, and anything darker than the teal shade's darkest is lifted to it.
"""
import colorsys

import numpy as np
from PIL import Image

RAMPS = {
    'teal': ['#14222c', '#1c3440', '#2a4c58', '#3e6a70', '#5c8c8c'],
    'slate': ['#1c2c3c', '#2c4a5c', '#3d5068', '#5c7890', '#8cb0c0'],
    'laterite': ['#4a1e1a', '#7a3024', '#a8482c', '#cf6a38', '#e89a54'],
    'earth': ['#3c241c', '#5e3626', '#864a2e', '#a86238', '#c88a50'],
    'honey': ['#5a4634', '#8c6c46', '#b88e56', '#dcb878', '#f2deaa'],
    'bleached': ['#56605e', '#8a9088', '#b8b8a4', '#dcd8c0', '#f4f0dc'],
    'leaf': ['#24382c', '#3a5434', '#5a7038', '#8a9448', '#c4c070'],
    'straw': ['#8a6a30', '#b89040', '#d8b860', '#f0dc98'],
    'timber': ['#3a2a22', '#5a3e2a', '#8a6238', '#b8895a', '#d8b47c'],
    'light': ['#f0d070', '#f8e8a0', '#fff6d0'],
}
FLOOR = '#14222c'


def rgb(hex_colour):
    return tuple(int(hex_colour[i:i + 2], 16) for i in (1, 3, 5))


def ramp(*names):
    return np.array([rgb(colour) for name in names for colour in RAMPS[name]], dtype=float)


PALETTE = ramp(*RAMPS)
LEAF = ramp('leaf')


def nearest(colours, palette):
    distance = ((colours[:, None, :] - palette[None, :, :]) ** 2).sum(axis=2)

    return palette[np.argmin(distance, axis=1)]


def saturated_green(colours):
    # hue 100 to 160 degrees at saturation over 0.55: the hero's green, and Krea's emerald grass
    hsv = np.array([colorsys.rgb_to_hsv(*(colour / 255)) for colour in colours])
    if not len(hsv):
        return np.zeros(0, bool)
    hue = hsv[:, 0] * 360

    return (hue >= 100) & (hue <= 160) & (hsv[:, 1] > 0.55)


def leafed(colours):
    light = colours.mean(axis=1) / 255
    index = np.clip((light * len(LEAF) * 1.2).astype(int), 0, len(LEAF) - 1)

    return LEAF[index]


def lifted(colours):
    # nothing darker than the teal shade's darkest: black is lifted to it
    floor = np.array(rgb(FLOOR), dtype=float)
    dark = colours.sum(axis=1) < floor.sum()
    out = colours.copy()
    out[dark] = floor

    return out


def toward_ramps(image, strength=0.45, palette=PALETTE, lift=True):
    values = np.asarray(image.convert('RGBA')).astype(float)
    solid = values[..., 3] > 0
    if not solid.any():
        return image.convert('RGBA')
    colours, inverse = np.unique(values[solid][:, :3], axis=0, return_inverse=True)

    moved = colours + (nearest(colours, palette) - colours) * strength
    green = saturated_green(colours)
    if green.any():
        moved[green] = leafed(colours[green])
    if lift:
        moved = lifted(moved)

    out = values.copy()
    out[solid, :3] = moved[inverse.reshape(-1)]

    return Image.fromarray(np.clip(np.rint(out), 0, 255).astype(np.uint8), 'RGBA')


def to_ramp(image, names, strength=1.0, low=4, high=96):
    # the picture's own light and shade laid onto one material's ramps, dark to light, so its
    # shapes stay and its colour becomes that material's (a slate sheet refolded to earth)
    return to_colours(image, [colour for name in names for colour in RAMPS[name]], strength, low, high)


def to_colours(image, hexes, strength=1.0, low=4, high=96):
    values = np.asarray(image.convert('RGBA')).astype(float)
    solid = values[..., 3] > 0
    if not solid.any():
        return image.convert('RGBA')
    colours = np.array([rgb(colour) for colour in hexes], dtype=float)
    colours = colours[np.argsort(colours.sum(axis=1))]
    light = values[..., 0] * 0.3 + values[..., 1] * 0.59 + values[..., 2] * 0.11
    lo, hi = np.percentile(light[solid], [low, high])
    share = np.clip((light - lo) / max(hi - lo, 1), 0, 0.999)
    target = colours[(share * len(colours)).astype(int)]
    values[..., :3] += (target - values[..., :3]) * strength

    return Image.fromarray(np.clip(np.rint(values), 0, 255).astype(np.uint8), 'RGBA')
