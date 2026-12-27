"""The small things of two pictures of ChatGPT, a painted pixel to a pixel, on one sheet (`chatgpt/rework/dust-and-egrets-own.png`): six heaps
of a broken pot, eight puffs of dust by day and at dusk, four wisps of it by day and at dusk, sand that runs over an edge, two egrets and the
flat shadow of a flier.

    ~/flux3-env/bin/python pk_dust_own.py

    from pk_dust_own import things
"""
from functools import cache

import numpy as np
from PIL import Image

from pk_moat_painted_own import own
from pk_own_grid import at_its_own_grid, pinkness, trimmed
from pk_wall_painted_cut import PAINTINGS

NAME, WIDE, APART, MAGENTA = 'dust-and-egrets-own', 340, 4, (255, 0, 255)
SMALL, BIRDS = 'small-things-raw', 'rice-and-egret-raw'
FINE = {'size': 4.3}
# each kind: its picture, how large its painted pixels are, its first row on the sheet and the first past it, and each one's box
KINDS = {
    'heap': (SMALL, FINE, (2, 21), ((115, 70, 268, 114), (365, 51, 533, 114), (621, 44, 793, 113), (877, 43, 1045, 113), (1134, 66, 1301, 113),
                                    (1392, 28, 1568, 112))),
    'puff': (SMALL, FINE, (24, 45), ((127, 222, 217, 248), (312, 202, 436, 246), (509, 182, 666, 246), (742, 170, 958, 246), (1025, 156, 1322, 246),
                                     (1397, 201, 1453, 243), (1472, 221, 1507, 243), (1528, 225, 1559, 243))),
    'dusk-puff': (SMALL, FINE, (48, 69), ((127, 356, 215, 380), (313, 336, 433, 380), (510, 314, 666, 380), (743, 302, 959, 380),
                                          (1028, 289, 1323, 380), (1402, 336, 1458, 380), (1481, 356, 1518, 380), (1542, 362, 1570, 380))),
    'wisp': (SMALL, FINE, (72, 83), ((81, 460, 355, 478), (431, 455, 756, 482), (832, 447, 1160, 485), (1230, 442, 1593, 485))),
    'dusk-wisp': (SMALL, FINE, (86, 97), ((79, 556, 355, 574), (430, 553, 756, 577), (832, 544, 1160, 579), (1230, 539, 1594, 580))),
    'running': (SMALL, FINE, (100, 133), ((182, 634, 244, 767), (425, 634, 496, 768), (668, 634, 746, 769), (913, 634, 999, 769),
                                          (1158, 634, 1256, 771), (1401, 634, 1508, 771))),
    'egret-rests': (BIRDS, {'size': 6.55, 'slack': 1.2, 'pull': 0.2}, (136, 166), ((354, 590, 508, 767),)),
    'egret-cleans': (BIRDS, {'size': 6.7, 'slack': 1.2, 'pull': 0.2}, (168, 198), ((1119, 574, 1282, 767),)),
    'shadow': (BIRDS, {'size': 5.9}, (200, 209), ((271, 865, 1403, 916),)),
}


def sheet():
    on = np.full((max(rows[1] for _, _, rows, _ in KINDS.values()) + 2, WIDE, 3), MAGENTA, np.uint8)
    for picture, grid, (_, below), boxes in KINDS.values():
        art, left = np.array(Image.open(PAINTINGS / f'{picture}.png').convert('RGB')), APART
        for box in boxes:
            piece = at_its_own_grid(art, box, **grid)
            high, wide = piece.shape[:2]
            there = piece[..., 3] > 0
            on[below - high:below, left:left + wide][there] = piece[there][:, :3]
            left += wide + APART

    return on


@cache
def things(kind):
    """All of a kind from left to right, clear round them. Their rims are a little tinted: only their light is good there."""
    first, below = KINDS[kind][2]
    art = own(NAME)[first:below]
    whole = np.dstack([art, np.where(pinkness(art) < 200, 255.0, 0)])
    there = (whole[..., 3] > 0).any(0)
    found, start = [], None
    for column in range(WIDE):
        if there[column] and start is None:
            start = column
        elif start is not None and not there[column:column + APART].any():
            found.append(trimmed(whole[:, start:column] * (whole[:, start:column, 3:] > 0)))
            start = None

    return found


if __name__ == '__main__':
    Image.fromarray(sheet()).save(PAINTINGS / f'{NAME}.png', optimize=True)
