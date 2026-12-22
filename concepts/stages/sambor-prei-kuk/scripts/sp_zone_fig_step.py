"""The step up out of the Fig Ruin's rubble pit, laid over the ground's own (`dress/fi-step.png`): its paving
whole from end to end, and under it broken brick with the day on it, down behind the ragged end of the pit's
paving. Cut to that one spot (col 23), in the kit's own bricks and paving.

    python3 sp_zone_fig_step.py [--look]
"""
import numpy as np
from PIL import Image

import sp_art as art
from sp_dress_kit import dice, save
from sp_zone_fig_draw import blank, dot, looked, only_looking, tuft

BACK = art.GAME / 'backdrops/sambor-prei-kuk'
SIZE = (34, 64)
MORTAR = (26, 35, 44)
# lit rim, body, the body's shade, its foot
WARM = [(166, 122, 82), (138, 94, 65), (120, 82, 61), (92, 66, 56)]
DEEP = [(140, 98, 70), (112, 78, 60), (94, 68, 58), (70, 58, 58)]
COOL = [(98, 104, 72), (84, 72, 62), (70, 66, 62), (54, 58, 62)]
# (left, top, width, height, tones); row 0 is twelve over the step's walk, row 24 under it
BRICKS = [
    (19, 3, 11, 6, WARM), (18, 10, 14, 6, DEEP), (18, 17, 8, 6, WARM), (27, 17, 6, 6, COOL),
    (4, 25, 12, 7, WARM), (17, 24, 12, 7, WARM), (2, 33, 7, 6, DEEP), (10, 32, 14, 7, WARM), (25, 32, 5, 6, COOL),
    (9, 40, 11, 7, WARM), (21, 40, 8, 6, DEEP), (4, 48, 13, 6, DEEP), (18, 47, 7, 5, COOL),
]
WALK, PIT = 12, 36


def laid_brick(values, box, rng):
    """a brick of the kit: its corners worn round, a lit rim along its top and left, shade under it"""
    x0, y0, wide, high, tones = box
    for y in range(-1, high + 1):
        for x in range(-1, wide + 1):
            corner = (x in (-1, wide)) and (y in (-1, high))
            if not corner:
                dot(values, x0 + x, y0 + y, MORTAR)

    for y in range(high):
        for x in range(wide):
            if x in (0, wide - 1) and y in (0, high - 1):
                continue

            lit = y == 0 or (x == 0 and y < high - 2)
            tone = 0 if lit else 3 if y == high - 1 else 2 if x >= wide - 2 or rng.random() < 0.16 else 1
            dot(values, x0 + x, y0 + y, tones[tone])


def paving():
    """the kit's own strip of grass and paving, thirteen rows with its dark foot"""

    return np.asarray(Image.open(BACK / 'top-sp-fig.png').convert('RGBA'))[13:27]


def topped(values, strip, box, ends):
    """`box` is (left, right, first row, where in the strip it starts); `ends` how far in each row is at a side,
    and no left end where it goes on out of the ground's own"""
    left, right, row, start = box
    for y, inset in enumerate(ends[0]):
        for x in range(left + inset, right - ends[1][y]):
            tone = strip[y, start + x - left]
            if tone[3] == 255:
                dot(values, x, row + y, tone[:3])

        if any(ends[0]):
            dot(values, left + inset, row + y, (214, 190, 152) if 2 < y < 8 else MORTAR if y > 9 else (150, 148, 90))


def step():
    rng = dice('fi-step')
    values = blank(*SIZE)
    for box in BRICKS:
        laid_brick(values, box, rng)

    strip = paving()
    whole = [0] * len(strip)
    # the step's own paving, and the last of the pit's, broken off under the step
    topped(values, strip, (1, 18, WALK - 2, 71), ([2, 1, 1, 0, 0, 0, 1, 0, 0, 1, 1, 2, 3, 4], whole))
    topped(values, strip, (0, 9, PIT - 2, 104), ([0] * 14, [0, 0, 1, 1, 0, 1, 2, 2, 1, 3, 3, 4, 5, 6]))
    for x, foot in ((4, PIT), (9, PIT + 1), (15, WALK)):
        tuft(values, x, foot, rng)

    return Image.fromarray(values, 'RGBA')


def main():
    made = {'fi-step': step()}
    looked(made, 10)
    if not only_looking():
        save(made['fi-step'], 'fi-step')

    print({name: image.size for name, image in made.items()})


if __name__ == '__main__':
    main()
