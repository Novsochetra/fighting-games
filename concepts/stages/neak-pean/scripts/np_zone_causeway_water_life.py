"""What swims under the causeway's water: the painted carp of `life-fish-r2b` in olive, with the hand's repairs.
The rings on its water are cut by np_water_rings.py.
Run: PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_causeway_water_life.py"""
from PIL import Image

import np_art
from np_art import graded, save
from np_small_cut import centred, lifted
from np_touch import lay_again

FISH = np_art.RAW / 'round-2/neak-pean/np-life-fish-r2b_00001_.png'
# the carp's three strokes, in the painting's own pixels
CARP = ((170, 282, 488, 452), (522, 282, 846, 452), (882, 282, 1204, 452))
# under the causeway's water the carp go olive
OLIVE = (0.74, 0.9, 0.72)


def carp(wide, wash):
    """The painted carp's three strokes and the middle one again, heading right, all of one size."""
    strokes = [graded(lifted(FISH, box, wide=wide, colours=14), wash).transpose(Image.Transpose.FLIP_LEFT_RIGHT)
               for box in CARP]
    frames = centred(strokes, 'middle')

    return [*frames, frames[1]]


if __name__ == '__main__':
    names = [f'dress/cw-carp-{frame}.png' for frame in range(4)]
    for name, picture in zip(names, carp(20, OLIVE)):
        save(picture, name)

    lay_again([f'backdrops/neak-pean/{name}' for name in names])
