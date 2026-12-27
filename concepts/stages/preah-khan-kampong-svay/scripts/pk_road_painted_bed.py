"""The dry bed of the stream under the bridge (`road/painted-bed`): the cracked clods of `road-bridge`, and before them the worn bank of
`road-way-parts`, turned over, as the hollow's two steps down to it. The clods lie over the bank's foot, and end there along their
own dark cracks.

    ~/flux3-env/bin/python pk_road_painted_bed.py
"""
import numpy as np

from pk_road_painted_own import off_the_key, own
from pk_road_painted_stones import toned
from pk_wall_painted_cut import LUMA, flip, lay_on
from pk_wall_painted_fitted import fitted
from pk_wall_painted_save import save

# the picture: its size, and where the bed and the bank lie in it
WIDE, HIGH, BED_AT, BANK_AT = 414, 32, (68, 16), (1, 0)
# the bed: its stretch of the scene with the light edge first, and its tones by their light
BED = (73, 210, 419, 226)
CLODS = ((56, 34, 25), (78, 43, 28), (104, 58, 36), (122, 70, 43), (142, 86, 53), (176, 118, 72), (214, 158, 100))
CLODS_AT = (34, 56, 74, 90, 104, 128, 160)
# the bank in its sheet, what the light of its red is among those tones, the rows of its risers that go, as one step of the road is
# eight rows, and how much longer its second step is
BANK, BANK_LIGHTS, GONE, STEP, LONGER = (15, 123, 111, 160), (24, 40, 54, 66, 80, 118, 204), (6, 15, 16), (36, 65), 3
# from about which column on the clods lie over its foot, how far a crack may be from there, and how dark one is
OVER, NEAR, CRACK = 92, 9, 72
# here the light on the bed's edge is broken: these columns of it lie a row lower, and beside them a crack comes up to the edge
LOWER = ((99, 113), (139, 146), (163, 186), (214, 222), (246, 271), (298, 306), (327, 352), (377, 389))


def clods():
    x0, y0, x1, y1 = BED
    art = own('road-bridge')[y0:y1, x0:x1]
    floor = toned(np.dstack([art, np.full(art.shape[:2], 255.0)]), CLODS, CLODS_AT)
    column, row = BED_AT
    on = np.zeros((HIGH, WIDE, 4))
    lay_on(on, floor, column, row)
    lay_on(on, flip(floor)[:, -column - 6:], 0, row)

    return on


def bank():
    piece = np.delete(flip(toned(off_the_key('road-way-parts', BANK), CLODS, BANK_LIGHTS)), GONE, 0)
    left, past = STEP

    return np.concatenate([piece[:, :left], fitted(piece[:, left:past], LONGER), piece[:, past:]], 1)


def along_a_crack(on):
    """The clods from the crack on that is nearest in every row."""
    light = on[..., :3] @ LUMA
    columns = np.arange(OVER - NEAR, OVER + NEAR)
    begins = [min(columns, key=lambda column: (light[row, column] > CRACK, abs(column - OVER))) for row in range(HIGH)]

    return on * (np.arange(WIDE) >= np.array(begins)[:, None])[..., None]


def worn(on):
    row = BED_AT[1]
    for left, past in LOWER:
        on[row, left:past] = on[row + 1, left:past]
        for column in (left, past):
            darkest = row + 2 + (on[row + 2:row + 6, column, :3] @ LUMA).argmin()
            on[row:row + 2, column] = on[darkest, column]

    return on


def bed():
    floor = worn(clods())
    on = np.zeros_like(floor)
    lay_on(on, bank(), *BANK_AT)

    return lay_on(on, along_a_crack(floor), 0, 0)


if __name__ == '__main__':
    save('painted-bed', bed(), 40, 'road')
