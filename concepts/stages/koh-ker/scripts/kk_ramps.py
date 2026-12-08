"""The build spec's palette ramps (0.4) and the folds that bring a Koh Ker picture into them: every
colour leans toward its nearest ramp colour, saturated greens turn to the leaf ramp (the hero's
green is his alone), and nothing stays darker than the deepest teal shade.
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
    # what the ramps do not hold and the small things need: flame, white petals, iron, water
    'extra': ['#e8782c', '#fffdf0', '#6c7c84', '#a4b4b8', '#3c8c8c'],
}
DEEPEST = '#14222c'


def rgb(hex_colour):
    return tuple(int(hex_colour[i:i + 2], 16) for i in (1, 3, 5))


PALETTE = np.array([rgb(colour) for ramp in RAMPS.values() for colour in ramp], dtype=float)
LEAF = np.array([rgb(colour) for colour in RAMPS['leaf']], dtype=float)


def nearest(colours, palette):
    distance = ((colours[:, None, :] - palette[None, :, :]) ** 2).sum(axis=2)

    return palette[np.argmin(distance, axis=1)]


def hero_green(colours):
    # hue 95 to 165 degrees and saturated: emerald, the hero's own
    out = np.zeros(len(colours), bool)
    for i, (red, green, blue) in enumerate(colours / 255):
        hue, saturation, value = colorsys.rgb_to_hsv(red, green, blue)
        out[i] = 95 / 360 <= hue <= 165 / 360 and saturation > 0.5 and value > 0.25
    return out


def leafed(colours):
    # a green by its brightness along the leaf ramp
    grey = colours @ np.array([0.3, 0.59, 0.11])
    steps = LEAF @ np.array([0.3, 0.59, 0.11])
    index = np.abs(grey[:, None] - steps[None, :]).argmin(axis=1)

    return LEAF[index]


def lifted(colours):
    # nothing darker than the deepest teal shade
    floor = np.array(rgb(DEEPEST), dtype=float)
    dark = colours.sum(axis=1) < floor.sum()
    colours[dark] = floor

    return colours


def in_ramps(image, strength=0.6, colours=None):
    values = np.asarray(image.convert('RGBA')).copy()
    solid = values[..., 3] > 0
    paint = values[solid][:, :3].astype(float)
    if not len(paint):
        return image.convert('RGBA')

    unique, inverse = np.unique(paint, axis=0, return_inverse=True)
    green = hero_green(unique)
    unique[green] = leafed(unique[green])
    unique = unique + (nearest(unique, PALETTE) - unique) * strength
    unique = lifted(unique)
    values[solid, :3] = np.clip(np.rint(unique[inverse.ravel()]), 0, 255).astype(np.uint8)
    out = Image.fromarray(values, 'RGBA')
    if colours:
        from pv_cut import fold
        out = fold(out, colours)

    return out
