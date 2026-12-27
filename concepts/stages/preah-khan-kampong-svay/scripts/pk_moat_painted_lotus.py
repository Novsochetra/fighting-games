"""The lotus of the Lily Moat, half closed for the night: a group before the raft (`moat/lotus-front`), cut by the screen's foot, and a
low bed in the shallow water by the bridge's torn end (`moat/lotus-bed`), both from the sheet `moat-parts`; and another group before the
far quay (`moat/lotus-landing`) from `moat-landing-parts-own`.

    ~/flux3-env/bin/python pk_moat_painted_lotus.py
"""
import numpy as np

from pk_moat_painted_keep import kept
from pk_moat_painted_own import PARTS, cut
from pk_moat_painted_scene import SHEET, without_specks
from pk_moat_painted_tones import CUP, LEAF, graded, off_the_key
from pk_wall_painted_cut import LUMA, flip, lay_on, solid
from pk_wall_painted_sheets import neighbours

# the group without the one leaf that stands up on its stalk: the rest of the stalk, over the leaves, goes as well
GROUP, BED, STALK = (222, 61, 306, 90), (222, 102, 306, 116), (50, 55, 12)
# the screen ends in the middle of the flowers, so the leaves of the group lie so much higher between them, each with a rim of its own
# in place of the dark there; and turned over under those, for a shaken camera
HIGHER, OF_A_LEAF = 8, 84
# the leaf on the stalk lies flat on the water past the last flower: its box, its column and its row, and so many columns more
FLAT, FLAT_AT, MORE = (265, 54, 289, 63), (76, 7), 16
# a pixel with so many of a cup round it is a petal's shade and no leaf; a cup is no smaller than so many
PETALS, LEAST = 5, 12
TONES = 9
# the other group on its sheet, without its high leaf: that one's last row, the columns of its stalk and the row the stalk goes down
# to. Beside it the two single leaves: box, column, row
OTHER, HIGH_LEAF = (91, 57, 170, 81), (5, 40, 48, 13)
SINGLE, ALONG, LOW, ACROSS = (((226, 66, 249, 75), 0, 8), ((183, 66, 216, 77), 112, 10)), 27, 1, 145


def flowers(art):
    """The mask of the cups: what is cream, pink or orange."""
    red, green, blue = (art[..., channel] for channel in range(3))

    cups = without_specks(solid(art) & (red > 150) & (blue > 0.42 * red) & (green > 0.3 * red), LEAST)

    return solid(art) & (cups | (neighbours(cups, 1).sum(0) >= PETALS))


def lotus(box):
    """Its leaves, and its flowers."""
    return in_the_dusk(off_the_key(SHEET, box))


def in_the_dusk(art):
    cups = flowers(art)[..., None]

    return graded(art * ~cups, LEAF, TONES, rounds=0), graded(art * cups, CUP, 6, rounds=0)


def group():
    leaves, cups = lotus(GROUP)
    leaves[:STALK[2], STALK[0]:STALK[1]] = 0
    # the high leaf's own last rows
    leaves[:3, 43:67] = 0
    light = without_specks(leaves @ (*LUMA, 0) > OF_A_LEAF, LEAST)
    leaves[~light & (neighbours(light, 1).sum(0) == 0)] = 0
    on = flip(leaves).copy()
    on[:HIGHER * 2] = 0
    lay_on(on, leaves[HIGHER:], 0, 0)
    on = np.pad(on, ((0, 0), (0, MORE), (0, 0)))
    lay_on(on, lotus(FLAT)[0], *FLAT_AT)

    return lay_on(on, cups, 0, 0)


def bed():
    leaves, cups = lotus(BED)

    return lay_on(leaves, cups, 0, 0)


def landing():
    leaves, cups = in_the_dusk(cut(PARTS, OTHER))
    leaves[:HIGH_LEAF[0]] = leaves[:, HIGH_LEAF[1]:HIGH_LEAF[2]][:HIGH_LEAF[3]] = 0
    on = np.zeros((len(leaves) + LOW, ACROSS, 4))
    for box, column, row in SINGLE:
        lay_on(on, in_the_dusk(cut(PARTS, box))[0], column, row)
    for part in (leaves, cups):
        lay_on(on, part, ALONG, 0)

    return on


if __name__ == '__main__':
    kept('lotus-landing', landing())
    kept('lotus-front', group())
    kept('lotus-bed', bed())
