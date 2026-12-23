"""The light the moat throws up (`fx/moat-ripple-0..7`): a net of it that wavers over the undersides, the
columns' feet and the lowest course, only where stone in the shade looks down on open water. Laid on as light, so
the stones' own faces show in it."""
from functools import cache

import numpy as np
from PIL import Image

from bm_kit_matter import noise
from bm_pieces import WEIGHTS
from bm_scene_causeway_road import WIDE, COLUMN, road

FRAMES = 8
TOP, FOOT = 150, 197
REACH = 30
# what is added to the stone: the net, and its knots
NET, KNOT = (14, 24, 20), (30, 42, 32)
# where no light comes up: the bank, the stair on its foot, the walled-up chamber with the lamp, and the stage,
# whose joists lie too low
SHUT = ((0, COLUMN(54)), (COLUMN(456), COLUMN(529)), (COLUMN(958), WIDE))


@cache
def lit_places():
    """Stone in the shade with open air not far under it, or close over the water."""
    pixels = np.asarray(road())[TOP:FOOT]
    solid = pixels[..., 3] > 0
    light = pixels[..., :3] @ WEIGHTS
    # never on moss or on what the day has lit: there it would only glare
    mossy = pixels[..., 1].astype(int) > np.maximum(pixels[..., 0], pixels[..., 2]).astype(int) + 14
    dim = solid & (light < 142) & (light > 34) & ~(mossy & (light > 84))
    below = np.zeros(solid.shape, bool)
    for by in range(1, REACH):
        below[:-by] |= ~solid[by:]

    rows = np.arange(TOP, FOOT)[:, None]
    # no more than a hand over the water, and never on a joint
    out = dim & (light > 58) & (rows > 178) & (below | (rows > 184))
    for left, right in SHUT:
        out[:, left:right] = False

    return out


def drifting(lattice, seed, turn):
    """Smooth noise that goes round on the spot and is where it was after one turn."""
    size = (WIDE, 64)

    return np.cos(turn) * noise(size, lattice, seed) + np.sin(turn) * noise(size, lattice, seed + 1)


def ripple(frame):
    turn = frame / FRAMES * 2 * np.pi
    rows = np.arange(TOP, FOOT)
    near = np.clip((rows[:, None] - TOP) / (FOOT - TOP), 0, 1)
    size = (WIDE, 64)
    first = (drifting((15, 7), 71, turn) + noise(size, (21, 8), 73) * 0.8)[rows % 64]
    second = (drifting((11, 6), 75, -turn) + noise(size, (17, 9), 77) * 0.8)[rows % 64]

    # two nets of light, thick near the water and thin higher up; they are brightest where they cross
    wide = 0.02 + near ** 3 * 0.14
    net = (np.abs(first) < wide).astype(int) + (np.abs(second) < wide)
    patchy = noise(size, (46, 22), 79)[rows % 64] + near * 0.9 > 0.1
    on = lit_places() & patchy

    out = np.zeros((FOOT - TOP, WIDE, 4), np.uint8)
    out[on & (net > 0)] = (*NET, 255)
    out[on & (net > 1)] = (*KNOT, 255)

    return Image.fromarray(out)
