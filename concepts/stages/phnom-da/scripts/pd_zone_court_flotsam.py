"""What is left of the raiders' camp, afloat on the court's water."""
import random

import numpy as np
from PIL import Image

from pd_hill_kit import canvas

WOODEN = ('#2e1c18', '#54301f', '#7c4a2c', '#a8683a', '#e6b066')
WOVEN = ('#2a1a18', '#5c3e28', '#8a6238', '#b98a4a', '#ecc276')


def crate(side=17, lean=19):
    """A raiders' crate on its corner: frame, planks and one brace, each pixel looked up in the crate
    as it would stand."""
    turn, half = np.radians(lean), side / 2
    out = Image.new('RGBA', (side + 8, side + 8))
    middle = out.width / 2 - 0.5
    for y in range(out.height):
        for x in range(out.width):
            across = (x - middle) * np.cos(turn) + (y - middle) * np.sin(turn) + half
            down = (y - middle) * np.cos(turn) - (x - middle) * np.sin(turn) + half
            if not (0 <= across < side and 0 <= down < side):
                continue
            edge = min(across, down, side - across, side - down)
            tone = 4 if min(across, down) < 1.1 else 0 if edge < 1 else 3 if edge < 3.2 else 1 if edge < 4 else 2
            if edge >= 4 and (abs(across - down) < 1.3 or down % 4 < 0.8):
                tone = 3 if abs(across - down) < 1.3 else 1
            colour = WOODEN[tone]
            out.putpixel((x, y), tuple(int(colour[i:i + 2], 16) for i in (1, 3, 5)) + (255,))

    return out


def plank(length, thick, seed):
    """A board of the raiders' deck afloat, a little tilted: its lit top, a nail, a split end."""
    rng = random.Random(seed)
    out = Image.new('RGBA', (length, thick + 2))
    for x in range(length):
        rise = 1 if x < length * 0.3 else 0
        for row in range(thick):
            tone = 4 if row == 0 else 3 if row == 1 else 1
            if x == length - 1 and row == 0 and rng.random() < 0.6:
                continue
            colour = WOODEN[tone if (x + seed) % 9 else 2]
            out.putpixel((x, row + 1 - rise), tuple(int(colour[i:i + 2], 16) for i in (1, 3, 5)) + (255,))

    return out


def basket():
    """One of the raiders' baskets on its side, its dark mouth to the left, its weave in the sun."""
    out = Image.new('RGBA', (17, 12))
    for x in range(17):
        half = 5.6 - (x / 16) ** 2 * 1.8
        for y in range(12):
            off = (y - 5.5) / half
            if abs(off) > 1:
                continue
            mouth = x < 4 and ((x - 3.2) / 3.2) ** 2 + off ** 2 < 0.86
            weave = (x + (y // 2) * 2) % 4
            tone = 0 if mouth else 4 if off < -0.72 else 3 if weave == 0 and off < 0.2 else 2 if off < 0.35 else 1
            if x in (4, 5) and not mouth:
                tone = 4 if off < 0 else 3
            colour = WOVEN[tone]
            out.putpixel((x, y), tuple(int(colour[i:i + 2], 16) for i in (1, 3, 5)) + (255,))

    return out


def flotsam():
    """What is left of the raiders' camp once the Yeak has thrown it off the causeway."""
    return {'court-crate-adrift': afloat(crate(), 9), 'court-plank-long': afloat(plank(22, 3, 4), 1),
            'court-plank-short': afloat(plank(13, 3, 7), 1), 'court-basket-adrift': afloat(basket(), 4)}


def afloat(whole, under):
    """A thing cut on the water `under` rows over its foot, its ring broken round it."""
    line = whole.height - under
    out = canvas(whole.width + 4, line + 2)
    out.alpha_composite(whole.crop((0, 0, whole.width, line)), (2, 0))
    for x in range(1, whole.width + 2):
        if x % 7 not in (2, 5):
            out.putpixel((x, line), (206, 196, 164, 255))
        if x % 9 in (3, 4, 5):
            out.putpixel((x + 1, line + 1), (150, 128, 92, 255))

    return out
