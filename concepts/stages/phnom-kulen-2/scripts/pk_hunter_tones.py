"""The paintings of the Prism Hunter's crystal and light, toned to the evening he fights in: each colour the painter was
told to use (chatgpt/orders_3.py) has its own there, read off the game's screen (the slate blue of the ship and the road,
the mauve of the low sky), and what lies between two of them goes between theirs. Only colours change, no pixel moves.
"""
import numpy as np
from PIL import Image

NEAR = 3.2


def _rgb(text):
    return [int(text[i:i + 2], 16) for i in (1, 3, 5)]


STONES = {'#8f8a86': '#727885', '#5f5c5e': '#4a505f', '#3a383c': '#2a2f3c'}
# glass: it mirrors the sky, and only its palest yellow is his own light
GLASS = {
    **STONES,
    '#fffdf0': '#b7a8b1', '#fcf7b0': '#dccb88', '#fbc840': '#7c7a93', '#ec9a2c': '#5b5d77', '#c0661f': '#424960',
    '#7c3a18': '#2b3143', '#3a1710': '#11141c', '#b9a6c8': '#92757c', '#7d6f9c': '#5f5668',
}
# glass that is out, and its dust: no light of his is left in it
SPENT = {**GLASS, '#fcf7b0': '#9a8f98'}
# light: its heart as in his own core, and its edge gone to dusk
LIGHT = {
    **STONES,
    '#fffdf0': '#f6eec2', '#fcf7b0': '#e2d084', '#fbc840': '#b89c6c', '#ec9a2c': '#8b7678', '#c0661f': '#625b6f',
    '#7c3a18': '#3b4257', '#3a1710': '#151822', '#b9a6c8': '#92757c', '#7d6f9c': '#5f5668',
}

# the thread that warns of it, to be seen on the pale sky and the dark ship
THREAD = {**LIGHT, '#fbc840': '#eedb90', '#ec9a2c': '#cdb277'}


def toned(picture, tones):
    pixels = np.asarray(picture.convert('RGBA'))
    solid = pixels[..., 3] > 0
    colours, back = np.unique(pixels[solid][:, :3], axis=0, return_inverse=True)
    told = np.array([_rgb(key) for key in tones], float)
    there = np.array([_rgb(value) for value in tones.values()], float)
    away = np.sqrt(((colours[:, None, :].astype(float) - told) ** 2).sum(-1)) + 1e-3
    share = away ** -NEAR
    share /= share.sum(1, keepdims=True)

    out = pixels.copy()
    out[solid, :3] = np.rint(share @ there).astype(np.uint8)[back.reshape(-1)]

    return Image.fromarray(out)
