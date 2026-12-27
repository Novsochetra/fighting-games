"""The dust under hooves and wheels (`assets/sprites/fx`, a pixel to a world pixel), out of ChatGPT's puffs, wisps and running sand
(`pk_dust_painted_parts.py`). `pkHoofPuff` and `pkWheelDust`: an ox and a cart's wheel on the lake's dry mud (the elephant's dust:
`pk_pixellab_stone_dust.py`, that of who walks, leaps and falls: `pk_pixellab_feet.py`). `pkSpill`: what runs over an edge, and the same
in the brown of the galleries, `pkSpillStone`.

    ~/flux3-env/bin/python pk_dust_painted.py
"""
import numpy as np

from pk_dust_painted_parts import MUD, SAND, STONE, frame, saved, toned
from pk_wall_painted_cut import lay_on

# frame by frame: a part, how far out from the middle, and how many rows off the ground. First it lies low, then the puffs swell and run
# out, and at last single caps lift off strokes that draw thin. No puff stands on the ground itself, or its foot would be a ruled line
HOOF = (
    'haze12 5 1, dim-crumb 4 0, glow10 6 0 | haze12 6 1, dim-tuft 5 0, glow10 7 0',
    'haze14 7 1, dim-tuft 6 1, glow12 8 0 | haze16 9 1, dim-head-4 8 1, crumb 8 1, glow12 10 0',
    'haze16 8 1, dim-tuft 7 1, gleam12 9 0 | haze18 11 1, dim-head-4 9 1, dim-crumb 16 1, gleam14 12 0',
    'thread16 9 1, dim-tuft-1 7 3 | thread18 12 1, dim-tuft 10 3, dim-crumb-1 16 2',
    'thread12 10 1, dim-crumb-1 7 4 | thread16 13 1, dim-tuft-1 11 5',
    'thread10 10 2 | thread12 14 1, dim-crumb-1 11 7',
    '| thread10 15 2',
)
# it lies back from the wheel, which stands so far from the picture's left
WHEEL, WHEEL_AT = (
    '| haze12 4 1, dim-crumb 3 0, glow10 5 0',
    '| haze18 7 1, dim-head-4 5 1, glow12 7 0',
    '| haze22 10 1, dim-head-3 7 1, dim-tuft 14 1, crumb 8 1, glow16 11 0',
    '| haze26 12 1, dim-head-4 8 2, dim-tuft 17 1, gleam18 13 0',
    '| haze24 14 1, dim-tuft 9 3, dim-tuft-1 18 2, gleam14 16 0',
    '| thread22 15 1, dim-tuft-1 11 5, dim-crumb-1 19 3',
    '| thread16 18 1, dim-crumb-1 14 6',
    '| thread10 21 2',
), 34
# what runs over an edge hangs from it. Frame by frame: which of the painted streams, its first row and the first past it, and where in the
# frame it begins; the ledge it runs off on the painting is not in these columns and rows
SPILL_SIZE, STREAM, STREAM_AT = (16, 44), slice(9, 15), 5
SPILL = (
    ((4, 6, 11, 0),), ((4, 6, 20, 0), (1, 9, 12, 15)), ((4, 6, 25, 0), (1, 9, 20, 20)), ((1, 10, 14, 0), (3, 7, 26, 5), (1, 9, 24, 25)),
    ((0, 9, 12, 4), (2, 7, 26, 12), (1, 9, 21, 32)), ((1, 12, 26, 21), (0, 9, 15, 37)), ((0, 9, 22, 30),),
)
# in the galleries it ends after so many rows, or it would hang before the wall like a pale rope
STONE_ROWS = 12


def spilled(streams, rows):
    on = np.zeros((SPILL_SIZE[1], SPILL_SIZE[0], 4))
    for number, first, past, row in streams:
        lay_on(on, toned('running', number)[first:past, STREAM], STREAM_AT, row)
    on[rows:] = 0

    return on


def main():
    for ground, ramp in {'': SAND, 'Stone': STONE}.items():
        saved(f'pkSpill{ground}', [spilled(streams, STONE_ROWS if ground else SPILL_SIZE[1]) for streams in SPILL], ramp)

    saved('pkHoofPuff', [frame((44, 12), text) for text in HOOF], MUD)
    saved('pkWheelDust', [frame((44, 12), text, WHEEL_AT) for text in WHEEL], MUD)


if __name__ == '__main__':
    main()
