"""The outer gallery that still stands out in the forest beside the Gallery Roofs, so far off that it is a line of
pillars under half a vault and no more: few flat tones, a gold edge where the evening meets it, its west end come down
bay by bay."""
import numpy as np
from PIL import Image

from bm_scene_roofs_tones import MID_STONE

WIDE, TALL = 104, 40
# the vault stands from here on, its first stones each a step farther back than the course under it
VAULT, STEP = 34, 3
EAVE, HEAD, FOOT = 12, 16, 33
PILLARS = range(7, WIDE - 4, 11)
# its east end: the last pillar's far side, which the eave and the ridge stand out over
END = 99
# how much of the west's pillars is left, from the first on: the row each ends on
BROKEN = (25, 21, 17)
DEEP, SHADE, FACE, LIT, GOLD = 0, 1, 2, 3, 6


def vault(tone, y, x):
    """Its courses, each a little in from the one below, their ends stepped where the rest fell."""
    course = (EAVE - y) // 4
    first = VAULT + course * STEP
    crown = 2
    there = (y < EAVE) & (y >= crown) & (x >= first) & (x < END + 1 + (y > 5))
    tone[there] = np.where(y % 4 == 3, SHADE, np.where(y < 6, LIT, FACE))[there]
    # what is left of the finials along its ridge
    tone[(y < crown) & (y >= crown - 2) & (x > VAULT + 8) & (x < END) & (x % 7 == 1) & (x % 21 != 1)] = SHADE


def bays(tone, y, x):
    """Pillars and the dark between them, the eave's beam over those that still bear it."""
    whole = (x >= VAULT - 6) & (x < END)
    tone[(y >= HEAD) & (y < FOOT) & whole] = DEEP
    for number, left in enumerate(PILLARS):
        top = BROKEN[number] if number < len(BROKEN) else HEAD
        shaft = (x >= left) & (x < left + 4) & (y >= top) & (y < FOOT)
        tone[shaft] = np.where(x == left, LIT, np.where(x == left + 3, SHADE, FACE))[shaft]
        head = (x >= left - 1) & (x < left + 5) & (y >= top) & (y < top + 2)
        tone[head & (number >= len(BROKEN))] = FACE

    beam = (y >= EAVE) & (y < HEAD) & (x >= VAULT - 6) & (x < END + 3)
    tone[beam] = np.where(y == EAVE, LIT, np.where(y == HEAD - 1, SHADE, FACE))[beam]


def gallery():
    y, x = np.mgrid[0:TALL, 0:WIDE]
    tone = np.full((TALL, WIDE), -1)
    bays(tone, y, x)
    vault(tone, y, x)
    base = (y >= FOOT) & (x >= 1) & (x < END + 2)
    tone[base] = np.where(y == FOOT, LIT, np.where((x + y // 4 * 5) % 13 == 0, SHADE, FACE))[base]
    solid = tone >= 0
    over = np.pad(solid, 1)[:-2, :-2] | np.pad(solid, 1)[:-2, 1:-1]
    tone[solid & ~over] = GOLD
    out = np.zeros((TALL, WIDE, 4), np.uint8)
    out[solid, :3], out[solid, 3] = MID_STONE[tone[solid]], 255

    return Image.fromarray(out)
