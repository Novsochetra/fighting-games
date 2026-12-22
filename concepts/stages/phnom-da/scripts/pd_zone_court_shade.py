"""Light and shade laid softly over the court's stone: what the kerb throws on the wall under it, the
dusk the wall runs into under the tower, the low sun's shade on the paving, the wet under the drain,
and a niche lamp's light on the bricks round it."""
import random

import numpy as np
from PIL import Image


def under_shade(width):
    """The kerb's own shade on the wall, three rows of it, its last row broken."""
    out = np.zeros((4, width, 4), np.uint8)
    out[0], out[1], out[2] = (34, 16, 24, 150), (34, 16, 24, 110), (34, 16, 24, 70)
    out[3, [x for x in range(width) if (x * 5 // 7) % 3]] = (34, 16, 24, 40)

    return Image.fromarray(out)


def dusk(width=122, tall=36):
    """The wall cools as it runs in under the tower: the dusk deepens in four ragged steps."""
    rng = random.Random(18)
    out = np.zeros((tall, width, 4), np.uint8)
    for y in range(tall):
        ragged = rng.randint(-3, 3) + (6 if (y // 9) % 2 else 0)
        for x in range(width):
            step = int(np.clip((x + ragged) / width * 4.6, 0, 4))
            out[y, x] = (38, 40, 70, (0, 26, 48, 68, 84)[step])

    return Image.fromarray(out)


def stain(width=12, tall=26):
    """The wet run down the face under the drain's lip, darkest in its middle, soft at its edges."""
    out = np.zeros((tall, width, 4), np.uint8)
    for y in range(tall):
        for x in range(width):
            middle = 1 - abs(x - width / 2 + 0.5) / (width / 2)
            fade = 1 - y / tall
            alpha = max(0.0, middle * 1.4 - 0.25) * (0.35 + 0.65 * fade)
            out[y, x] = (38, 22, 20, int(min(1, alpha) * 120))

    return Image.fromarray(out)


def thrown(width, lead, seed, tall=6):
    """What stands between the paving and the low sun throws its shade along the slab to the right:
    deepest near its foot, `lead` columns to come up, then thinner in ragged steps till it is gone."""
    rng = random.Random(seed)
    out = np.zeros((tall, width, 4), np.uint8)
    for y in range(tall):
        slip = rng.randint(-3, 3)
        for x in range(width):
            far = (x + slip - lead) / (width - lead)
            deep = (x + slip) / lead if x < lead else 1 - max(far, 0)
            out[y, x] = (64, 32, 34, (0, 40, 76, 108, 128)[int(np.clip(deep * 4.6, 0, 4))])

    return Image.fromarray(out)


def lamp_pool(size=(54, 46), seed=5):
    """A lamp's light on the bricks round its niche, to be added to them: three steps of ember whose
    edges run ragged along the courses, never a disc."""
    rng = random.Random(seed)
    width, tall = size
    out = np.zeros((tall, width, 4), np.uint8)
    for y in range(tall):
        ragged = rng.uniform(-0.09, 0.09)
        for x in range(width):
            far = np.hypot((x - width / 2 + 0.5) / (width / 2), (y - tall * 0.56) / (tall / 2)) + ragged
            far += rng.uniform(-0.05, 0.05)
            step = sum(far < edge for edge in (0.95, 0.72, 0.5))
            # not on the niche itself, whose flame has a light of its own
            niche = abs(x - width / 2 + 0.5) < 9 and 11 <= y < 33
            if step and not niche:
                out[y, x] = (*((30, 11, 2), (62, 25, 6), (92, 42, 12))[step - 1], 255)

    return Image.fromarray(out)


def bowl_pool(size=(46, 30), seed=9):
    """The bowl's light by the tower's door, on the plinth, the sill and the nearest treads, to be
    added to them: two steps of orange, ragged along the courses and longer than they are high."""
    rng = random.Random(seed)
    width, tall = size
    out = np.zeros((tall, width, 4), np.uint8)
    for y in range(tall):
        ragged = rng.uniform(-0.12, 0.12)
        for x in range(width):
            far = np.hypot((x - width / 2 + 0.5) / (width / 2), (y - tall * 0.45) / (tall / 2)) + ragged
            step = sum(far < edge for edge in (0.9, 0.56))
            if step:
                out[y, x] = (*((40, 17, 4), (84, 40, 11))[step - 1], 255)

    return Image.fromarray(out)


def candle_glow():
    """The small lamp inside the door breathing: two steps of warmth, no wider than the dark it is in."""
    out = np.zeros((13, 8, 4), np.uint8)
    out[1:12, 1:8], out[4:10, 3:7] = (26, 12, 4, 255), (58, 30, 10, 255)

    return Image.fromarray(out)


def shades():
    return {'court-kerb-stain': stain(), 'court-shade-head': thrown(70, 1, 3), 'court-shade-pedestal': thrown(40, 7, 8), 'court-shade-paving': under_shade(128),
            'court-shade-tower': under_shade(116), 'court-dusk': dusk()}
