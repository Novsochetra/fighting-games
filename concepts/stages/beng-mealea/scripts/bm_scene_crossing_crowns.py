"""Trees of the moat's shores drawn clump by clump, so each is whole on every side: round heads of leaves
lit from the upper left, their own shade under them, sky between the outer ones, a pale trunk."""
import numpy as np

from bm_art import trimmed, without_specks
from bm_kit_matter import LIGHT, calmed, noise
from bm_scene_crossing_parts import RAMPS, picture

# steps of the ramp: the deep between two heads, and the brightest leaf of the brightest
DEEP, TOP = 1, 6
# room round a crown for the heads that lean out of it
AIR = 14


def heads(wide, tall, seed, size):
    """(middle x, middle y, radius) of every head of leaves, the upper ones first: rows of them, each set
    in the gaps of the one over it, as far as the crown's own round reaches."""
    random = np.random.default_rng(seed)
    out = []
    step = size * 0.98
    for row in range(int(tall / step) + 1):
        y = size * 0.75 + row * step
        share = np.clip((y - tall * 0.56) / (tall * (0.56 if y < tall * 0.56 else 0.5)), -1, 1)
        half = wide / 2 * (1 - share ** 2) ** 0.62 - size * 0.7
        x = -half + (row % 2) * size * 0.8
        while x <= half:
            out.append((wide / 2 + x + random.uniform(-0.35, 0.35) * size, y + random.uniform(-0.3, 0.3) * size,
                        size * random.uniform(0.82, 1.3)))
            x += size * random.uniform(1.45, 2.0)

    return sorted(out, key=lambda head: head[1])


def crown(wide, tall, seed, size=0, bright=0.0):
    """Tones of one crown, NaN in the air: the deep of it first, then head over head, each lit on its upper
    left and gone into the deep on its lower right."""
    size = size or 3.2 + min(wide, tall * 1.7) * 0.062
    room = (wide + 2 * AIR, tall + 2 * AIR)
    y, x = np.mgrid[0:room[1], 0:room[0]].astype(float)
    ragged = noise(room, (4, 3), seed) * 0.2 + noise(room, (2, 2), seed + 1) * 0.14
    leaves = noise(room, (3, 2), seed + 2) * 0.5
    tones = np.full(y.shape, np.nan)
    for cx, cy, radius in heads(wide, tall, seed, size):
        across, down = (x - cx - AIR) / radius, (y - cy - AIR) / (radius * 0.74)
        far = np.hypot(across, down) + ragged
        lit = across * LIGHT[0] + down * LIGHT[1]
        whole = ((cx - wide / 2) / wide * LIGHT[0] + (cy - tall / 2) / tall * LIGHT[1]) * 2
        tones[(far < 1.28) & np.isnan(tones)] = DEEP + 0.3 * (whole > 0)
        tone = 3.0 + bright + lit * 1.9 + whole * 1.6 + leaves
        tones = np.where((far < 1) & (lit > -0.42 + ragged), np.clip(tone, DEEP + 1, TOP), tones)

    return calmed(tones)


def trunk(wide, tall, seed, spread=2.2):
    """A pale silk-cotton trunk lit on its left, its buttresses spread at the foot."""
    room = int(wide * spread * 2) + 6
    y, x = np.mgrid[0:tall, 0:room].astype(float)
    down = y / max(1, tall - 1)
    half = wide / 2 * (1 + (spread - 1) * np.clip((down - 0.72) / 0.28, 0, 1) ** 2 + 0.12 * (1 - down))
    middle = room / 2 + noise((tall + 1, 2), (23, 2), seed)[0][:tall, None] * wide * 0.16
    across = (x - middle) / half
    grain = noise((room, tall), (2, 9), seed + 1) * 0.55
    tones = 4.6 - across * 1.7 + grain
    # the buttresses are ribs with shade between them
    ribs = np.sin(across * 7 + seed) * np.clip((down - 0.7) / 0.3, 0, 1) * 1.2

    return np.where(np.abs(across) <= 1, np.clip(tones + ribs, 1, 7), np.nan)


def painted(tones, ramp):
    """Tones as a picture in one of the moat's ramps."""
    solid = ~np.isnan(tones)
    colours = RAMPS[ramp]
    steps = np.clip(np.nan_to_num(tones).round().astype(int), 0, len(colours) - 1)

    return picture(colours[steps], solid)


def leaves(wide, tall, seed, ramp='leaf', **look):
    return trimmed(without_specks(painted(crown(wide, tall, seed, **look), ramp), 12))


def bole(wide, tall, seed, **look):
    return painted(trunk(wide, tall, seed, **look), 'stone')
