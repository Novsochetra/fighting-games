"""What stones and heavy feet strike out of a floor, painted by PixelLab (`pixellab/dust`), a pixel to a world pixel: `stone-burst`,
what a great stone strikes up where it lands in the galleries, and `stone-spill`, dry dust that pours out of a roof where it tears (the
backdrop's `fx`), and `pkStepPuff`, what the elephant's feet drive out of the lake's dry mud (`assets/sprites/fx`). The dust of the
gate's roof: `pk_pixellab_roof_dust.py`.

    ~/flux3-env/bin/python pk_pixellab_stone_dust.py
"""
from pk_pixellab_dust import DUST, HALL, run, saved
from pk_pixellab_strips import coloured, inks, packed, painted
from pk_wall_painted_cut import lay_on

MUD = inks('#c08a4c', '#c99655', '#d2a05c', '#dcab66', '#e5b974', '#efca88')
FRAMES = 9
# left, top, right, bottom of the canvas: a burst stands on its row 61, a spill leaves the stone at its row 15
STRIKE_BOX, POURS_BOX = (12, 12, 104, 78), (0, -1, 92, 71)
# after the first bits a heap flies up, and falls in on itself where it stood. Its two highest pictures would hide the fallen stone
STRIKES, HEAP_BOX = ('strike-0', *run('heap', 4, 2, 3, 4, 5, 6, 7, 8)), (2, 2, 94, 68)
# the streams have smooth heads: the wall's low torn dust lies over them. Which, and its row
TORN, TORN_LEFT = ((0, -52), (0, -51), (0, -50), (0, -49)), -10
# then the roof gives no more, and what was in the air breaks up and falls: picture by picture what is painted, and how many rows lower
# it is than that. The torn band over the first of them was painted as one long arch: what is above this row goes
TRICKLES, TRICKLES_BOX, ARCH = ((0, 6), (1, 16), (1, 30), (3, 0), (3, 16)), (10, 6, 102, 78), 23
# a step's dust comes up out of the ground: picture by picture what is painted, and how many rows of it are still under the ground, or
# are the straight line it was painted on
STEPS, STEP_BOX = ((0, 12), (1, 4), (2, 2), (3, 2), (4, 3), (5, 1), (6, 0), (7, 0), (8, 0)), (20, 19, 120, 41)


def strike(number):
    name = STRIKES[number]

    return coloured(painted(f'dust/{name}', STRIKE_BOX if name == 'strike-0' else HEAP_BOX), DUST, HALL)


def trickle(number):
    left, top, right, bottom = TRICKLES_BOX
    name, fallen = TRICKLES[number]
    piece = coloured(painted(f'dust/trickle-{name}', (left, top - fallen, right, bottom - fallen)), DUST, HALL)
    if name == 0:
        piece[:ARCH - top + fallen] = 0

    return piece


def spill(number):
    if number >= len(TORN):
        return trickle(number - len(TORN))

    torn, row = TORN[number]
    streams = coloured(painted(f'dust/pours-{number}', POURS_BOX), DUST, HALL)

    return lay_on(streams, coloured(painted(f'dust/thins-{torn}'), DUST, HALL), TORN_LEFT, row)


def step(number):
    name, under = STEPS[number]
    left, top, right, bottom = STEP_BOX

    return coloured(painted(f'dust/puff-{name}', (left, top - under, right, bottom - under)), DUST, MUD)


if __name__ == '__main__':
    saved('stone-burst', [strike(number) for number in range(FRAMES)])
    saved('stone-spill', [spill(number) for number in range(FRAMES)])
    packed('pkStepPuff', [step(number) for number in range(FRAMES)])
