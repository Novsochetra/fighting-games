"""Mist that tiles sideways: low banks that lie on the water or the floor, and long torn streaks for the
air over it; once for the morning, once for the blue hour. Each bank is one body of air, thin and level,
that the wind draws out to the right till it tears; nothing in it has an outline of its own, or it would
read as a pile of plates. Three flat steps of cover, dithered along their seams only.
"""
import numpy as np
from PIL import Image

from bm_fx_tools import rough
from bm_glow import threshold
from bm_inks import HAZE, SKY, WATER

WIDE, LOW, HIGH = 512, 60, 44
COVERS = np.array([0, 0.15, 0.28, 0.42])
# its shaded underside, its body, what of its back has the light
TONES = dict(
    morning=np.array([SKY['moat'][2], HAZE['moat'], SKY['moat'][5]], float),
    dusk=np.array([HAZE['heap'], SKY['heap'][4], WATER['blue'][5]], float),
)
# each streak of a bank: (where its thickest part is, its row, how far it runs to the left and to the
# right of there, how thick it is, how dense). What is between two banks is clear air
LOW_STREAKS = (
    (104, 41, 74, 150, 9, 1.0), (62, 47, 44, 92, 5, 0.74), (150, 33, 52, 86, 5, 0.6), (196, 47, 50, 74, 4, 0.52),
    (352, 44, 66, 120, 8, 0.95), (398, 37, 40, 78, 4.5, 0.6), (322, 50, 34, 90, 4, 0.55),
)
HIGH_STREAKS = (
    (86, 24, 58, 112, 6, 0.9), (118, 17, 40, 70, 3.6, 0.56), (232, 33, 36, 74, 4, 0.68),
    (374, 25, 48, 104, 5.5, 0.85), (346, 31, 30, 66, 3, 0.5),
)


def streak(place, reach, thick, height, bends):
    """How dense the air of one streak is at each pixel: full near its head, thin and long to the right,
    its back closer over it than its underside hangs."""
    (middle, row), (left, right) = place, reach
    across = ((np.arange(WIDE) - middle + WIDE / 2) % WIDE - WIDE / 2)[None]
    along = np.clip(np.where(across < 0, -across / left, across / right), 0, 1)
    swells = np.where(across < 0, 1 - along ** 2.2, (1 - along) ** 0.85)
    down = np.arange(height)[:, None] - row - bends * (1 + 2 * along)
    half = thick * (0.35 + 0.65 * swells) * np.where(down < 0, 0.72, 1.25)

    return np.clip(1.25 - np.abs(down) / half, 0, 1) * np.clip(swells * 1.7, 0, 1), along


def bank(streaks, height, seed):
    """All its air together: where two streaks meet they only grow denser, and no edge shows."""
    bends = 1.1 * rough(WIDE, height, (64, 60), seed)
    torn = 0.62 * rough(WIDE, height, (38, 3.4), seed + 1) + 0.4 * rough(WIDE, height, (15, 2.2), seed + 2)
    air = np.zeros((height, WIDE))
    for middle, row, left, right, thick, dense in streaks:
        body, along = streak((middle, row), (left, right), thick, height, bends)
        # the further from its head, the more of it the wind has torn out
        body = np.clip(body + torn * (0.2 + 0.7 * along) * (body > 0), 0, 1)
        air = 1 - (1 - air) * (1 - dense * body)

    return air


def steps_of(air):
    """Its cover in flat steps, each dithered into the next over a narrow seam."""
    at = np.clip(air * 1.06 - 0.06, 0, 1) * (len(COVERS) - 1) * 1.12
    seam = np.clip((at % 1 - 0.5) * 2.6 + 0.5, 0, 1)

    return np.minimum(np.floor(at) + (threshold(*air.shape) < seam), len(COVERS) - 1).astype(int)


def tones_of(air, step, seed):
    """Shade under it, and light on its back only here and there, in short runs."""
    height = air.shape[0]
    above, below = np.roll(air, 2, axis=0), np.roll(air, -2, axis=0)
    under = (air - below > 0.14) & (air < 0.62)
    back = (step >= 2) & (np.roll(step, 1, axis=0) < step) & (air > above)
    runs = rough(WIDE, height, (9, 60), seed + 3) + 0.5 * rough(WIDE, height, (31, 60), seed + 4) > 0.42

    return np.where(back & runs, 2, np.where(under, 0, 1))


def drawn(streaks, height, seed, tones):
    air = bank(streaks, height, seed)
    step = steps_of(air)
    out = np.dstack([tones[tones_of(air, step, seed)], COVERS[step] * 255]).round().astype(np.uint8)
    out[step == 0] = 0

    return Image.fromarray(out)


def pictures():
    out = {}
    for name, tones in TONES.items():
        out[f'mist-low-{name}'] = drawn(LOW_STREAKS, LOW, 6, tones)
        out[f'mist-high-{name}'] = drawn(HIGH_STREAKS, HIGH, 15, tones)

    return out
