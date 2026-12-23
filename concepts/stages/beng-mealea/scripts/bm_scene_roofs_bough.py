"""The bough that hangs into the top of the screen before the roofs, so near that it is only its own dark
shape and a thread of the evening along it. It keeps to the rows over the fight."""
import numpy as np
from PIL import Image

from bm_kit_matter import ramp
from bm_scene_roofs_net import laid

DARK = ramp('#13293c', '#18334a', '#1f4257', '#2b5562', '#46695a', '#8a7f45')
THREAD = (214, 168, 74)
# how far under the screen's top it hangs, clear of the score and the hearts
SUNK = 8
# its limbs, the thinnest first: [how thick, at its tip, its way]; and the leaves: [where, how long, how
# far each turns from straight down]
LIMBS = (
    (2, 1, [(40, 9), (50, 17), (58, 21)]), (2, 1, [(62, 7), (74, 13), (83, 21)]), (1.6, 1, [(24, 6), (30, 15), (33, 22)]),
    (5, 1.4, [(-6, -9), (22, 5), (44, 9), (66, 7), (92, 12)]),
)
LEAVES = (
    (12, 5, 13, 0.5), (20, 6, 15, -0.35), (33, 21, 14, 0.15), (30, 16, 12, 0.9), (28, 12, 11, -0.9), (44, 10, 14, -0.1), (50, 17, 12, 0.7),
    (58, 21, 14, 0.25), (56, 19, 12, -0.65), (66, 8, 13, 0.1), (74, 13, 12, -0.5), (83, 21, 13, 0.2), (81, 18, 11, 0.95), (79, 17, 11, -0.7), (92, 12, 13, 0.5), (90, 12, 12, -0.2),
)


def leaf(out, spot, number):
    """A fig's: narrow at its stalk, widest past its middle, drawn out to a drip tip; one half of it is
    lighter, its rib between them."""
    x0, y0, long, turn = spot
    y0 += SUNK
    y, x = np.mgrid[0:out.shape[0], 0:out.shape[1]]
    down = (y - y0) * np.cos(turn) + (x - x0) * np.sin(turn)
    aside = (x - x0) * np.cos(turn) - (y - y0) * np.sin(turn)
    at = down / long
    half = np.interp(at, (0, 0.12, 0.35, 0.6, 0.82, 1), (0.4, 1.6, 3.4, 3.7, 1.7, 0.4)) * long / 13
    there = (at >= 0) & (at <= 1) & (np.abs(aside) <= half)
    base = 1 + number % 3 * 0.5
    tone = np.where(aside < 0, base + 1.1, base) - (np.abs(aside) < 0.5) * 1 + (at > 0.7) * 0.4
    out[there] = np.dstack([DARK[np.clip(tone.round(), 0, 4).astype(int)], np.full(at.shape, 255)])[there]
    lit = there & (aside < -half + 1.0) & (at > 0.1) & (at < 0.86) & (number % 4 != 2)
    out[lit, :3] = THREAD


def bough(turned=False):
    out = np.zeros((50, 104, 4), np.uint8)
    for number, spot in enumerate(LEAVES[::2]):
        leaf(out, spot, number)

    for number, way in enumerate(LIMBS):
        laid(out, (*way[:2], [(x, y + SUNK) for x, y in way[2]]), DARK[:4], number)

    for number, spot in enumerate(LEAVES[1::2]):
        leaf(out, spot, number + 1)

    return Image.fromarray(out[:, ::-1] if turned else out)
