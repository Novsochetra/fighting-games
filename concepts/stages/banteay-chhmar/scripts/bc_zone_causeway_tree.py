"""The leaning tree on the causeway's drowned pier, its roots drawn in to grip the pier's sides, in two
frames of a slow sway.

    ~/flux3-env/bin/python bc_zone_causeway_tree.py
"""
import numpy as np
from PIL import Image

from bc_art import painting, save
from bc_dress_morning_tools import ORDERED, blank, finished, trim
from bc_zone_causeway_tones import is_leaf, ramped

LEAF = ('#22403e', '#365a45', '#55744a', '#7f9152', '#aeb068')
BARK = ('#2a3335', '#4a4a42', '#6f6550', '#94815f', '#b9a378')
# the pier is 48 wide: its middle under the trunk, and the row the roots spread on
PIER = (90, 138)
SPREAD = 97
GRIP = 5
# a piece stands on the ground under its middle, so clear columns bring the pier there
WIDE = 194


def tree():
    whole = painting(ORDERED / 'tamarind.png', colours=48)
    first = trim(whole.crop((0, 0, 172, 119)))

    wide = blank(WIDE, first.height)
    wide.alpha_composite(gripping(ramped(first, (LEAF, BARK), (is_leaf,))))

    return wide


def gripping(picture):
    """Roots past the pier's edges would lie on the air."""
    values = np.asarray(picture).copy()
    rows, columns = np.mgrid[0:picture.height, 0:picture.width]
    past = (columns < PIER[0] - GRIP) | (columns >= PIER[1] + GRIP)
    values[past & (rows >= SPREAD - 8) & (columns > 66)] = 0

    return Image.fromarray(values, 'RGBA')


def swayed(picture, step):
    """Only the crown moves, its tip first; the trunk's own rows stay."""
    if not step:
        return picture

    out = blank(picture.width, picture.height)
    crown = 46
    out.alpha_composite(picture.crop((0, crown, picture.width, picture.height)), (0, crown))
    out.alpha_composite(picture.crop((1, 0, picture.width, crown)), (0, 0))

    return out


if __name__ == '__main__':
    made = tree()
    print(made.size)
    for i, step in enumerate((0, 1)):
        save(finished(swayed(made, step)), f'dress/cz-tree-{i}.png')
