"""What is seen through an arch of the causeway: its soffit in shade over the whole width, the shaded
jamb on the left, the right one warm with the light off the water, and between them the still water
of the far side in level strokes, brightest in the middle, sliding a little from frame to frame."""
import random

import numpy as np

from pd_kit_matter import ramp

FRAMES = 4
FIRST = 4
VAULT = ramp('#1f1319', '#2c1a1e', '#3f2626', '#56362b', '#774c34', '#9c6b41')
WATER = ramp('#8c6a45', '#a98653', '#c4a067', '#dcbb7c', '#eed393', '#fbeab6', '#fff7d8')
# how thick the soffit's shade is at the crown, and how much lower it comes down at the sides
SOFFIT, SHOULDER = 6, 6
JAMBS = (3, 2)


def soffit_foot(share, spec):
    """The row the far mouth begins on, `share` of the way from its middle to its side: a low arch."""
    return FIRST + spec.get('soffit', SOFFIT) + SHOULDER * abs(share) ** 3


def opening(size, half_at, frame, spec):
    """`soffit`: how thick its shade is where it is not SOFFIT; `dim`: how much darker the water is in it."""
    width, tall = size
    out = np.zeros((tall, width, 4), np.uint8)
    middle, widest = width // 2, half_at(tall)
    vault(out, half_at, middle, random.Random(spec['seed']))
    for row in range(FIRST + spec.get('soffit', SOFFIT), tall):
        strokes(out, row, (middle, widest), frame, spec)

    return out


def vault(out, half_at, middle, rng):
    """The soffit's own courses, darkest at the crown; both jambs down to the water."""
    for row in range(FIRST, out.shape[0]):
        half = half_at(row)
        for x in range(-half, half):
            tone = 0.4 + (row - FIRST) * 0.09 + rng.gauss(0, 0.22) - (0.8 if (row + 1) % 5 == 0 else 0)
            tone += (2.2 if x >= half - JAMBS[1] else 0) + (0.4 if x < -half + JAMBS[0] else 0)
            out[row, middle + x] = (*VAULT[int(np.clip(round(tone), 0, 5))].astype(int), 255)


def strokes(out, row, across, frame, spec):
    """One row of the far water: level runs, each in one tone, those under the soffit in its shade."""
    middle, half = across
    rng = random.Random(spec['seed'] * 1000 + row)
    left, right = middle - half + JAMBS[0], middle + half - JAMBS[1]
    slip = round(1.5 * np.sin((frame / FRAMES + row * 0.19) * 2 * np.pi))
    x = left - rng.randint(4, 10)
    while x < right + 3:
        run = rng.randint(3, 11)
        centre = np.clip((x + run / 2 - middle) / half, -1, 1)
        under = row - soffit_foot(centre, spec)
        tone = 2.0 - spec.get('dim', 0) + min(under, 5) * 0.3 - abs(centre) * 0.9 + rng.choice((-1.1, -0.3, 0, 0, 0.3, 1.5))
        for column in range(max(left, x + slip), min(right, x + slip + run)):
            deep = row - soffit_foot((column + 0.5 - middle) / half, spec)
            if deep >= 0:
                light = tone if deep >= 2 else min(tone, 1.4 + deep)
                out[row, column, :3] = WATER[int(np.clip(round(light), 0, 6))]
        x += run


def shine(width=34, tall=13, seed=8):
    """The opening's light on the near water under it: level strokes narrowing away from it."""
    found = []
    for frame in range(FRAMES):
        rng = random.Random(seed)
        out = np.zeros((tall, width, 4), np.uint8)
        for row in range(tall):
            for _ in range(3 if row < 8 else 2):
                run = rng.randint(3, 10 - row // 3)
                x = round(rng.gauss(width / 2, width * (0.24 - row * 0.008))) - run // 2
                x += round(1.6 * np.sin((frame / FRAMES + row * 0.23) * 2 * np.pi))
                if rng.randrange(FRAMES) == frame:
                    continue
                tone = WATER[rng.choice((3, 4, 5, 6)) if row < 7 else rng.choice((2, 3, 4))]
                out[row, max(0, x):max(0, min(width, x + run))] = (*tone.astype(int), 235 - row * 9)
        found.append(out)

    return found
