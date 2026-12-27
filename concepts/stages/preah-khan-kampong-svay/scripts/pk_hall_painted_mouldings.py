"""The mouldings of the split tower, cut from the tower of ChatGPT's first scene: two thin worn bands with a joint every few
columns and one dark row under them. They lie close to the wall and have no light along their top, so that nobody takes them for
a step; only their end in the split has its gold. `pk_hall_painted_tower.py` lays them. Columns and rows are those of the
painting."""
import numpy as np

from pk_hall_painted_roof_stones import DUSK
from pk_wall_painted_cut import LUMA, cut, solid
from pk_wall_painted_fitted import fitted
from pk_wall_painted_tones import toned

SCENE = 'gal-scene'
# the outline of each, from a row on: (row, first column, past the last). The last rows are given with the row past them. The
# one on the right half has the broken stones on it that are left of the storey over it
OUTLINES = {
    'west-high': ((74, 193, 239), (76, 191, 239), (79, 192, 239), 80),
    'west-low': ((97, 188, 236), (98, 187, 236), (99, 184, 237), (100, 183, 237), (101, 182, 237), 104),
    'east-high': ((66, 253, 260), (67, 252, 261), (69, 252, 267), (70, 252, 268), (72, 252, 268), (73, 252, 286), (74, 253, 287),
                  (79, 253, 285), 80),
    'east-low': ((97, 257, 293), (98, 256, 294), (99, 256, 296), 104),
}
# the first row of the band itself
BANDS = {'east-high': 73}
# dark to light, and the light each next tone begins at
LEDGE = ((42, 28, 22), (76, 46, 30), (104, 63, 39), (121, 74, 46), (138, 86, 54))
LEDGE_LIGHTS = (36, 58, 80, 104)
CROWN, CROWN_LIGHTS = DUSK['rust'][:5], (40, 56, 66, 80)
# the light of the split: so light, in so many columns from the open side; dark to light, and the light each next tone begins at
GOLD_FROM, GOLD_DEEP = 112, 4
GOLD, GOLD_LIGHTS = ((150, 84, 40), (206, 122, 48), (236, 156, 66), (250, 190, 92)), (128, 158, 192)


def gold_of(piece, open_right):
    """The lit rim: the light pixels in one run from the open side."""
    turned = piece[:, ::-1] if open_right else piece
    light = np.where(solid(turned), turned[..., :3] @ LUMA, 0)
    before = np.logical_and.accumulate(~solid(turned), 1)
    run = np.logical_and.accumulate(before | (light > GOLD_FROM), 1) & solid(turned)
    run &= np.cumsum(~before, 1) <= GOLD_DEEP

    return run[:, ::-1] if open_right else run


def gilded(out, piece, gold):
    light = piece[..., :3] @ LUMA
    out[gold, :3] = np.array(GOLD, float)[np.searchsorted(GOLD_LIGHTS, light[gold])]
    out[gold, 3] = 255

    return out


def painted(name):
    """One of them as it is painted, without the sky round it."""
    *ends, past = OUTLINES[name]
    top, left, right = ends[0][0], min(first for _, first, _ in ends), max(last for *_, last in ends)
    piece = cut(SCENE, (left, top, right, past))
    for row in range(top, past):
        first, last = [end[1:] for end in ends if end[0] <= row][-1]
        piece[row - top, :first - left] = piece[row - top, last - left:] = 0

    return piece


def moulding(name, narrower=0):
    """`narrower`: so many columns, taken out where those that then meet are most alike."""
    piece = painted(name)
    band = BANDS.get(name, OUTLINES[name][0][0]) - OUTLINES[name][0][0]
    gold = gold_of(piece, name.startswith('west'))
    out = toned(piece, LEDGE, LEDGE_LIGHTS, 0)
    if band:
        out[:band] = toned(piece[:band], CROWN, CROWN_LIGHTS, 1)
        # the gold goes round the broken stones on their upper side too
        gold[:band] |= solid(piece)[:band] & (piece[:band, :, 1] > GOLD_FROM - 12)

    return fitted(gilded(out, piece, gold), wider=-narrower)
