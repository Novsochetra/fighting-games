"""The raiders' cover in the Dry Forest, bricks under a cloth: the painter ruled one cream line down the cloth's side
and one bar along its top, and speckled both baskets with cream. The cloth hangs from its two pegs in a sag with the
sun on its folds only, and the baskets keep a few bright canes.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_cloth.py     dress/hide-bricks.png, no other cover
"""
import numpy as np
from PIL import Image

CREAM = np.array([252, 237, 167])
PALE, MID, DIM, FOLD, UMBER = (190, 178, 146), (163, 152, 128), (126, 122, 110), (66, 81, 87), (45, 15, 17)
GOLD, CANE = (197, 144, 75), (163, 115, 57)
# the cloth: its columns, the row of its pegs, how far its top sags between them, and the first row of the baskets
LEFT, RIGHT, PEGS, SAG, BASKETS = 14, 42, 11, 4, 29
# where the sun catches its left side, as (first row, how many)
CAUGHT = ((13, 2), (18, 1), (21, 3), (27, 1))


def unruled(image):
    values = np.asarray(image.convert('RGBA')).copy()
    cream = np.abs(values[..., :3].astype(int) - CREAM).sum(axis=2) < 24
    for y in range(PEGS, BASKETS):
        lit = any(start <= y < start + long for start, long in CAUGHT)
        values[y, LEFT, :3] = PALE if lit else MID if y % 5 else DIM

    for x in range(LEFT + 1, RIGHT):
        # a cloth between two pegs hangs lowest in its middle
        share = (x - LEFT) / (RIGHT - LEFT)
        top = PEGS + round(SAG * 4 * share * (1 - share)) - 1
        for y in range(PEGS, PEGS + SAG + 2):
            if y < top:
                # the wall shows over the sag, its courses going on from beside the cloth
                values[y, x] = values[y, 7 + x % 6]
            elif y == top:
                values[y, x, :3] = UMBER
            elif y == top + 1:
                values[y, x, :3] = PALE if x % 9 in (2, 3, 4) else MID
            elif y == top + 2 and cream[y, x]:
                values[y, x, :3] = DIM if x % 9 in (6, 7) else MID

    rows, columns = np.nonzero(cream)
    for y, x in zip(rows, columns):
        if y >= BASKETS and (x * 3 + y * 5) % 7 > 1:
            values[y, x, :3] = GOLD if (x + y) % 3 else CANE
        elif PEGS <= y < BASKETS and tuple(values[y, x, :3]) == tuple(CREAM):
            values[y, x, :3] = MID

    return Image.fromarray(values, 'RGBA')


if __name__ == '__main__':
    from sp_covers import PLAIN, ZONE
    from sp_dress_kit import grounded, piece
    from sp_zone_forest_ink import saved

    sheet, box, size = PLAIN['bricks']
    stood = grounded(piece(sheet, box, ZONE['bricks'], **size), ZONE['bricks'], 'bricks', thick=1.2)
    saved(np.asarray(unruled(stood)), 'dress/hide-bricks.png')
