"""The kit under the painted ground, `pk-laterite`: what the drawer lays where the road is solid. The painting
(`pk_road_painted_ground.py`) covers all of it, so it has no grass, no rims and no corners of its own, only the same stone, a few
root hairs under what hangs, and clear cells.

    ~/flux3-env/bin/python pk_laterite_kit.py
"""
import numpy as np

from pk_laterite_lay import laid
from pk_laterite_rock import grain, inked
from pk_sheet import OUT, clear, colour, onto, palette_of, picture_of

NAME = 'pk-laterite'
SIZE = (160, 512)
CELL, ATLAS = 16, (176, 128)
COURSES = (14, 27, 42, 54, 70, 83, 97, 112, 126, 142)
# how light the stones are: the middle of the painted wall, which has the light itself
TONE, JOINT = 4.4, 2.6
HAIRS = ((37, 5), (38, 3), (142, 4), (211, 5), (213, 4), (300, 3), (377, 5), (466, 4))


def fill():
    """Each course begins at a column of its own and the first one in the middle of a stone, so it runs round both ways."""
    rng = np.random.default_rng(3)
    tones = np.full(SIZE, JOINT)
    speckle = grain(SIZE, (0, 0))
    for stone in laid(np.ones(SIZE, bool), (0, SIZE[1], COURSES), rng):
        at = np.s_[stone.top:stone.bottom - 1, stone.left:stone.right - 1]
        tones[at] = TONE + rng.normal(0, 0.3) + 0.8 * speckle[at]
        tones[stone.top, stone.left:stone.right - 1] += 0.8

    for top, bottom in zip((0, *COURSES), (*COURSES, SIZE[0])):
        tones[top:bottom] = np.roll(tones[top:bottom], int(rng.integers(8, SIZE[1])), axis=1)

    return inked(np.roll(tones, 6, axis=0))


def hairs():
    out = clear(5, SIZE[1])
    for x, length in HAIRS:
        out[:length, x] = [*colour('5e4636'), 255]

    return out


def main():
    wall = fill()
    atlas = clear(*ATLAS)
    atlas[3 * CELL:4 * CELL] = wall[:CELL, :ATLAS[1]]
    pictures = {'fill': wall, 'kit': atlas, 'fringe': hairs()}
    palette = palette_of(list(pictures.values()), 16)
    for part, art in pictures.items():
        picture_of(onto(art, palette)).save(OUT / f'{part}-{NAME}.png', optimize=True)
        print(f'{part}-{NAME}.png', art.shape[1], 'x', art.shape[0])


if __name__ == '__main__':
    main()
