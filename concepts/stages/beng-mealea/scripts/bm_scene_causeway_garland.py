"""Marigolds on a string (`dress/moat-garland-sway-0..5`), yesterday's on the great hood (`dress/moat-garland-faded-0..5`), and the gate house's own green (`fx/moat-roof-green-
0..5`): the crown of the little tree on its roof and the vines from its eaves, all moving in the morning's wind."""
import numpy as np
from PIL import Image

from bm_save import BACKDROPS, home_of
from bm_scene_causeway_block import Sheet, outlined
from bm_scene_causeway_gate import gate_house
from bm_scene_causeway_green import creeper

FRAMES = 6
BEAT = (0, 1, 1, 0, -1, -1)
# on the gate house's picture: the box of the tree's crown, and the row its trunk no longer moves from
CROWN, STEM = (118, 0, 150, 13), 22
# (column, row it hangs from, how long); the wall is behind some of them
VINES = ((14, 50, 17), (18, 53, 11), (173, 50, 15), (177, 48, 9), (74, 57, 9), (146, 57, 12))
BELOW = 82
# yesterday's flowers: what is left of their light, and the shade they have gone toward, so a fighter stands out of them
FADED, DUSK = 0.7, np.array([122, 128, 96])


# a marigold of the short string, and how its flowers and its two tied ends hang: their columns, and how low the
# string lies at each
FLOWER = ('.lg.', 'lggo', 'ggoo', '.oo.')
BEADS, SAG = (0, 22, 3, 19, 6, 16, 9, 13, 11), 6
INKS = dict(l=(255, 208, 74), g=(251, 162, 38), o=(214, 108, 28), s=(122, 150, 58), d=(74, 112, 58))


def short_garland(frame):
    """Nine marigolds for the little hood: as wide as its coil, both ends on the stone, a leaf at each."""
    out = np.zeros((20, 29, 4), np.uint8)
    for x in BEADS:
        share = x / BEADS[1]
        belly = 4 * share * (1 - share)
        y = round(2 + SAG * belly)
        by = round(BEAT[frame] * 0.8 * belly)
        for down, row in enumerate(FLOWER):
            for across, letter in enumerate(row):
                if letter != '.':
                    out[y + down, 2 + x + across + by] = (*INKS[letter], 255)

    for x, long in ((3, 6), (24, 8)):
        for down in range(long):
            by = round(BEAT[(frame + 2) % FRAMES] * down / long)
            ink = 'g' if down in (0, 1) else 's' if down % 3 else 'd'
            out[6 + down, x + by:x + by + (2 if down < 4 else 1)] = (*INKS[ink], 255)

    return Image.fromarray(out)


def garland(frame):
    """Its string stays where it is tied, its belly swings, its two loose ends a beat later."""
    still = np.asarray(Image.open(home_of(BACKDROPS / 'dress/moat-garland.png')).convert('RGBA'))
    tall, wide = still.shape[:2]
    out = np.zeros((tall + 1, wide + 4, 4), np.uint8)
    for x in range(wide):
        loose = x < 6 or x > wide - 7
        for y in range(tall):
            if not still[y, x, 3]:
                continue

            reach = y / tall if loose else min(1, y / 9)
            by = round(BEAT[(frame + (2 if loose else 0)) % FRAMES] * reach)
            out[y, x + 2 + by] = still[y, x]

    return Image.fromarray(out)


def faded_garland(frame):
    pixels = np.asarray(garland(frame)).copy()
    pixels[..., :3] = np.where(pixels[..., 3:] > 0, pixels[..., :3] * FADED + DUSK * (1 - FADED) * 0.8, 0)

    return Image.fromarray(pixels)


def crownless(house):
    """The gate house without what moves on it."""
    pixels = np.asarray(house).copy()
    left, top, right, foot = CROWN
    pixels[top:foot, left:right] = 0
    # the painting's own strands, thin and stiff, where they hang in the air
    for left, right in ((0, 20), (168, pixels.shape[1])):
        pixels[53:74, left:right] = 0

    return Image.fromarray(pixels)


def roof_green(frame):
    house = np.asarray(gate_house())
    out = np.zeros((BELOW, house.shape[1] + 4, 4), np.uint8)
    left, top, right, foot = CROWN
    for y in range(top, foot):
        by = round(BEAT[(frame + (y < 6)) % FRAMES] * 1.3 * (STEM - y) / STEM)
        row = house[y, left:right]
        seen = row[:, 3] > 0
        out[y, left + 2 + by:right + 2 + by][seen] = row[seen]

    vines = Sheet(out.shape[1], BELOW, 3)
    for column, row, long in VINES:
        turn = np.sin(2 * np.pi * (frame / FRAMES + column * 0.031))
        creeper(vines, column + 2, row, long, column, lambda share, turn=turn: int(round(turn * 1.8 * share ** 1.3)))

    hung = np.asarray(outlined(vines.painted())).copy()
    behind = np.zeros(hung.shape[:2], bool)
    behind[:, 2:-2] = house[:BELOW, :, 3] > 0
    hung[behind & ~vines.solid] = 0
    out[hung[..., 3] > 0] = hung[hung[..., 3] > 0]

    return Image.fromarray(out)
