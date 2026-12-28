"""What the small life of Banteay Chhmar is drawn with (bc_life_*.py): pixel rows into a picture, a
line round it, and keeping the pictures under `fx/`."""
import numpy as np
from PIL import Image

from bc_art import save


def rows(text, inks, pad=0):
    """A picture out of lines of letters, `.` clear; `pad` empty rows go under it."""
    lines = text.split() if isinstance(text, str) else list(text)
    lines = [*lines, *['.'] * pad]
    out = np.zeros((len(lines), max(map(len, lines)), 4), np.uint8)
    for y, line in enumerate(lines):
        for x, key in enumerate(line):
            if key != '.':
                tone = inks[key]
                out[y, x] = tone if len(tone) == 4 else (*tone, 255)

    return Image.fromarray(out)


def blank(width, height):
    return np.zeros((height, width, 4), np.uint8)


def dot(canvas, x, y, tone):
    if 0 <= round(y) < canvas.shape[0] and 0 <= round(x) < canvas.shape[1]:
        canvas[round(y), round(x)] = tone if len(tone) == 4 else (*tone, 255)


def outlined(canvas, tone):
    """A one pixel line round what is drawn, so it reads on any ground."""
    solid = canvas[..., 3] > 0
    near = np.zeros_like(solid)
    near[1:] |= solid[:-1]
    near[:-1] |= solid[1:]
    near[:, 1:] |= solid[:, :-1]
    near[:, :-1] |= solid[:, 1:]
    out = canvas.copy()
    out[near & ~solid] = (*tone, 255)

    return out


def framed(name, pictures):
    return {f'{name}-{i}': picture for i, picture in enumerate(pictures)}


def keep(found, folder='fx'):
    for name, picture in found.items():
        save(picture, f'{folder}/{name}.png')

    print(len(found), 'pictures kept in', folder)
