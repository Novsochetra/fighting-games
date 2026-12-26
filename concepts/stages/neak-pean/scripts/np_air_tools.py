"""What Neak Pean's air is drawn with (np_air*.py): soft light laid in a few flat steps, and
small pictures written a letter a pixel."""
import numpy as np
from PIL import Image


def stepped(strength, steps=4):
    """0..1 onto `steps` flat tones, their joins left hard: dithered ones show as a screen door."""
    return np.round(np.clip(strength, 0, 1) * steps) / steps


def picture(colour, alpha):
    """An RGBA picture of one colour (or a colour per pixel) under its own alpha, 0..255."""
    rgb = np.broadcast_to(np.array(colour, float), (*alpha.shape, 3))
    out = np.dstack([rgb, alpha]).round().clip(0, 255).astype(np.uint8)
    out[out[..., 3] == 0] = 0

    return Image.fromarray(out)


def glow(colour, strength, peak=1.0, steps=4):
    """Light for adding onto the picture: its tone steps down to nothing at the rim."""
    return picture(colour, stepped(strength, steps) * peak * 255)


def inked(rows, colours):
    """A small picture written row by row, a letter a colour, `.` clear."""
    height, width = len(rows), max(len(row) for row in rows)
    out = np.zeros((height, width, 4), np.uint8)
    for y, row in enumerate(rows):
        for x, letter in enumerate(row):
            if letter != '.':
                out[y, x] = (*colours[letter][:3], colours[letter][3] if len(colours[letter]) > 3 else 255)

    return Image.fromarray(out)
