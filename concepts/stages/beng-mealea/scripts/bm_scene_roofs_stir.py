"""The small things that move under the roofs of the Gallery Roofs: roots that sway from an eave, a rope's
end, motes in the light of a window."""
import numpy as np
from PIL import Image

from bm_inks import ROPE
from bm_scene_roofs_roots import COLD_ROOT, DAY_ROOT, hanging, root

# [x, share of the length, how thick] of each strand, two bunches unlike each other
BUNCHES = (
    ((3, 0.6, 2), (9, 1, 4), (14, 0.75, 3), (20, 0.5, 2), (25, 0.85, 3)),
    ((2, 0.45, 2), (6, 0.8, 3), (13, 0.4, 2), (17, 1, 3), (22, 0.62, 2), (27, 0.35, 2)),
)
SWING = (0, 1.4, 2.4, 1.2)
MOTE = ((255, 244, 200, 255), (253, 219, 124, 255), (214, 190, 130, 255))


def fringe(tall, cold=True, bunch=0, seed=0):
    """A bunch of roots on four beats of the draught."""
    strands = [(x, tall * share, across) for x, share, across in BUNCHES[bunch]]

    return [hanging(32, tall, strands, COLD_ROOT if cold else DAY_ROOT, tall + bunch * 5 + seed, blow) for blow in SWING]


def rope(tall=24):
    """The end of the raiders' rope, frayed, turning on itself as it hangs."""
    frames = []
    for blow in (-1.5, 0, 1.6, 0.4):
        pixels = np.zeros((tall, 12, 4), np.uint8)
        end = tall - 6
        root(pixels, [(6, 0), (6 + blow * 0.3, end * 0.5), (6 + blow, end)], (3, 3), ROPE[1:], 0, 4)
        for row in range(0, end):
            solid = np.flatnonzero(pixels[row, :, 3])
            if row % 4 == 3 and len(solid):
                pixels[row, solid, :3] = ROPE[1]

        for aside in (-2, 0, 2):
            root(pixels, [(6 + blow, end - 1), (6 + blow * 1.3 + aside, tall - 1)], (1, 1), ROPE[2:], 0, 2)

        frames.append(Image.fromarray(pixels))

    return frames


def motes(wide=54, tall=42, count=13, beats=8):
    """Dust in a window's light, each speck on a slow round of its own, going out where it leaves the
    light."""
    random = np.random.default_rng(6)
    starts = random.uniform((0, 0), (wide, tall), (count, 2))
    turns = random.uniform(0, 2 * np.pi, count)
    frames = []
    for beat in range(beats):
        pixels = np.zeros((tall, wide, 4), np.uint8)
        for number, ((x, y), turn) in enumerate(zip(starts, turns)):
            around = 2 * np.pi * beat / beats + turn
            column, row = int(x + np.cos(around) * 3), int(y + np.sin(around) * 2 - beat * tall / beats / 2 * (number % 2)) % tall
            if 0 <= column < wide and np.sin(around + number) > -0.55:
                pixels[row, column] = MOTE[number % 3]

        frames.append(Image.fromarray(pixels))

    return frames
