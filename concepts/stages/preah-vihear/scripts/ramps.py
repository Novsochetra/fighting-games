"""The build spec's palette ramps (0.4), and the fold that leans a picture's colours toward them.

Every exported file is folded toward these, so the paintings of many Krea sheets sit in one light:
each colour moves part of the way to its nearest ramp colour, and anything near the hero's own
green turns to dry olive (the green is his alone).
"""
import numpy as np
from PIL import Image

RAMPS = {
    'slate': ['#141a2a', '#1c2333', '#2a3550', '#3d4e6e', '#5a6c8c'],
    'sandstone': ['#5c4636', '#8a6a4a', '#b58450', '#d9a45e', '#f0c890'],
    'laterite': ['#5a2620', '#8a3e2c', '#b0553a', '#cf7a4a'],
    'light': ['#d9602a', '#f2843c', '#f4b860', '#ffd070', '#ffe6a8'],
    'sunset': ['#7a1e24', '#b8322a', '#e8562a', '#f2843c', '#f6c890'],
    'growth': ['#5c5a2c', '#7a7434', '#b0622e', '#e8c060', '#f4e0a0'],
    'timber': ['#3a2a22', '#5a3a26', '#8a5634', '#c07a44'],
}
OUTLINE = '#141a2a'


def rgb(hex_colour):
    return tuple(int(hex_colour[i:i + 2], 16) for i in (1, 3, 5))


def ramp(*names):
    return np.array([rgb(colour) for name in names for colour in RAMPS[name]], dtype=float)


PALETTE = ramp(*RAMPS)
OLIVE = np.array([rgb(colour) for colour in RAMPS['growth'][:3]], dtype=float)


def nearest(colours, palette):
    distance = ((colours[:, None, :] - palette[None, :, :]) ** 2).sum(axis=2)

    return palette[np.argmin(distance, axis=1)]


def hero_green(colours):
    red, green, blue = colours[:, 0], colours[:, 1], colours[:, 2]

    return (green > red + 24) & (green > blue + 12)


def toward_ramps(image, strength=0.45, palette=PALETTE):
    values = np.asarray(image.convert('RGBA')).astype(float)
    solid = values[..., 3] > 0
    colours, inverse = np.unique(values[solid][:, :3], axis=0, return_inverse=True)

    target = nearest(colours, palette)
    moved = colours + (target - colours) * strength
    green = hero_green(colours)
    if green.any():
        light = colours[green].mean(axis=1, keepdims=True) / 255
        moved[green] = OLIVE[np.clip((light[:, 0] * 3).astype(int), 0, 2)]

    out = values.copy()
    out[solid, :3] = moved[inverse.reshape(-1)]

    return Image.fromarray(np.clip(np.rint(out), 0, 255).astype(np.uint8), 'RGBA')
