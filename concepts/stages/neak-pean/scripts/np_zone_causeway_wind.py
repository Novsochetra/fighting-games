"""A breath of wind in the crowns of the Drowned Causeway: the fig on the gate (`cw-gate-crown`) and the old fig on
the shore (`cw-shore-crown`), each STEPS pictures laid over the finished tree. The painter's own tufts, cut as
rounded lumps, slide by one pixel, one group after another, over the crown that stands still.

    ~/flux3-env/bin/python np_touch.py lay           # the trees are mended by hand, so lay that first
    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_causeway_wind.py
"""
import numpy as np
from PIL import Image

from np_art import BACKDROPS, save

# the tree's picture and the box of its crown in it [left, top, right, foot]; the boughs that hang to the mooring keep still
CROWNS = {'cw-gate-crown': ('cw-gate', (74, 0, 120, 19)), 'cw-shore-crown': ('cw-shore-tree', (0, 0, 185, 52))}
# only leaves stir: their red lies no more than this over their green, and their green at least this over their blue
RED_OVER, BLUE_UNDER = 10, 8
# how a tuft goes aside, down and back; the groups follow each other by one step
WAY = ((0, 0), (1, 0), (1, 1), (0, 1))
GROUPS, STEPS = 3, 6
# a tuft's cell, and its rounded lump as (left, top, right, foot) in it
CELL, LUMP = (11, 7), ((2, 0, 9, 1), (1, 1, 10, 2), (0, 2, 11, 5), (1, 5, 10, 6), (3, 6, 8, 7))


def tufts(shape, group):
    mask = np.zeros(shape, bool)
    wide, tall = CELL
    for row in range(shape[0] // tall + 1):
        for column in range(-1, shape[1] // wide + 1):
            chance = (row * 5 + column * 7 + row * column) % (GROUPS + 1)
            if chance != group:
                continue

            x, y = column * wide + row % 2 * 5, row * tall + chance % 2
            for left, top, right, foot in LUMP:
                mask[y + top:y + foot, max(x + left, 0):max(x + right, 0)] = True

    return mask


def blown(crown, step):
    out = crown.copy()
    red, green, blue = (crown[..., part].astype(int) for part in range(3))
    leaves = (red - green < RED_OVER) & (green - blue >= BLUE_UNDER)
    for group in range(GROUPS):
        at = step - group
        across, down = WAY[at] if 0 <= at < len(WAY) else (0, 0)
        if not across and not down:
            continue

        moved = np.where((tufts(crown.shape[:2], group) & leaves)[..., None], crown, 0)
        out[down:, across:] = np.where(
            moved[:moved.shape[0] - down, :moved.shape[1] - across, 3:] > 0,
            moved[:moved.shape[0] - down, :moved.shape[1] - across], out[down:, across:],
        )

    return Image.fromarray(out)


if __name__ == '__main__':
    for name, (tree, box) in CROWNS.items():
        whole = Image.open(BACKDROPS / f'dress/{tree}.png').convert('RGBA')
        for step in range(STEPS):
            print(save(blown(np.asarray(whole.crop(box)), step), f'dress/{name}-{step}.png').name, box)
