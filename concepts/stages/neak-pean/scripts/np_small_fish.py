"""The carp that leaps beside the raft, two sheet pixels to a world pixel: the water he breaks (the
painted crowns of `d-falls`), then the painted silver carp of `life-fish-r2b` going up, over and down.
The game carries him along his arc, so the water stays where he left it.

    sprites/lake/np-leap-fish.png   7 cells of 60 x 56, the water's line on row 50

    ~/flux3-env/bin/python np_small_fish.py
"""
from functools import cache

from PIL import Image

import np_art
from np_art import GAME
from np_gallop_horse import row
from np_settle_together import settled_together
from np_small_cut import lifted_at
from np_touch_source import mended
from np_water_pieces import painted, trimmed_to

FISH = np_art.RAW / 'round-2/neak-pean/np-life-fish-r2b_00001_.png'
# going up, over and down, each in the painting's own pixels
ARC = ((172, 26, 472, 276), (512, 66, 852, 228), (884, 10, 1196, 260))
PER = 8.5
CELL, WATER, MIDDLE = (60, 56), 50, (30, 34)
# the crown's four sizes on the sheet of falls, at the craft's two pixels to one
CROWNS = ((188, 28, 216, 58), (226, 28, 266, 58), (272, 28, 316, 58), (320, 28, 368, 58))
# high, highest, falling, gone to a ring
BROKEN = (2, 3, 1, 0)


def broken_water(size):
    crown = trimmed_to(painted('d-falls', 384, stone=False), CROWNS[size])
    cell = Image.new('RGBA', CELL)
    cell.alpha_composite(crown, ((CELL[0] - crown.width) // 2, WATER + 1 - crown.height))

    return cell


@cache
def carps():
    """The three looks in the same few tones, with the hand's repairs (../touch/sources/leaping-carp-*)."""
    lifted = {look: lifted_at(FISH, box, PER, colours=16) for look, box in enumerate(ARC)}

    return {look: mended(fish, f'leaping-carp-{look}') for look, fish in settled_together(lifted, 0.02).items()}


def leaping(box):
    fish = carps()[ARC.index(box)]
    cell = Image.new('RGBA', CELL)
    cell.alpha_composite(fish, (MIDDLE[0] - fish.width // 2, MIDDLE[1] - fish.height // 2))

    return cell


def leap_fish():
    return row([*(broken_water(size) for size in BROKEN), *(leaping(box) for box in ARC)])


if __name__ == '__main__':
    leap_fish().save(GAME / 'sprites/lake/np-leap-fish.png', optimize=True)
