"""The raiders' long-tail boat, cut from the ordered picture: a slim blue hull, its motor on the
stern, its stem high and tied with a checked cloth. Nothing is resampled: the long middle and the
rise of the bow lose whole columns, the stem post whole rows, and the bow is set down on the stern.

Run with `~/flux3-env/bin/python pb_raider_boat.py`. The engine draws no sinking boat for the
bridge, so the picture's broken one is not cut.
"""
import numpy as np
from PIL import Image

from pb_art import GAME
from pb_covers_tools import placed, settled, thing, without

OUT = GAME / 'sprites/boats/pb-raiders.png'
# how far the bow is set down for its rim to meet the stern's
BOW_DROP = 24
# where the bow is laid over the stern's cut
BOW_AT = 81
# the top row of the gunwale on the far side
FAR_RIM = 26


def stern(hull):
    """The motor on a shorter shaft, and the hull as far as the gunwale begins to rise."""
    return without(hull.crop((0, 0, 96, hull.height)), columns=((8, 20), (57, 58)))


def bow(hull):
    """The rise to the stem, steeper and shorter, with a shorter post."""
    cut = without(hull.crop((193, 0, 243, hull.height)), columns=((5, 9), (14, 18), (22, 24), (27, 30)))

    return without(cut, rows=((11, 19), (23, 29)))


def mended(picture):
    """The far gunwale carried on behind the bow's rising one, and two loose specks taken off it."""
    values = np.asarray(picture).copy()
    for x in range(BOW_AT, BOW_AT + 7):
        for y in range(FAR_RIM, FAR_RIM + 3):
            if not values[y, x, 3]:
                values[y, x] = values[y, BOW_AT - 1]

    values[FAR_RIM - 1, 30:BOW_AT] = 0

    return Image.fromarray(values)


def boat():
    hull = without(thing('raider-boat', 0), rows=((63, 67),))
    size = (BOW_AT + bow(hull).width, hull.height - BOW_DROP)
    joined = placed(size, (stern(hull).crop((0, 0, BOW_AT, hull.height)), 0, -BOW_DROP),
                    (bow(hull), BOW_AT, 0))

    return settled(mended(joined))


def main():
    picture = boat()
    picture.save(OUT, optimize=True)
    print(picture.size, picture.getbbox())


if __name__ == '__main__':
    main()
