"""The diggers' stage at the tower stump in the Fig Ruin (`decks/sp-root-stage-64.png`, for a rise of 48): no
bamboo here but split boards laid in the forks of two living roots of the fig, tied down with bark rope, a shoot
of leaves at one end. As every deck on legs, its walk line is row 1 and it stands two rows into the ground.

    python3 sp_zone_fig_stage.py [--look]
"""
import numpy as np
from PIL import Image

from sp_dress_kit import dice, save
from sp_zone_fig_draw import BARK, blank, dot, looked, only_looking
from sp_zone_fig_ledge import DEEP, layered

SIZE = (68, 51)
WOOD = [(222, 202, 156), (186, 162, 118), (150, 128, 94), (112, 98, 78), (72, 72, 68), (40, 48, 52)]
ROPE = [(230, 204, 150), (180, 146, 100), (104, 84, 66)]
LEAF = [(188, 192, 104), (136, 148, 78), (92, 112, 72), (56, 76, 66)]
SHADE = (36, 46, 52)

FAR = [
    [(29, 9, 1.7), (31, 17, 1.4), (28, 25, 1), (30, 31, 0.6)], [(40, 9, 1.5), (39, 15, 1.1), (42, 21, 0.6)],
    [(1, 9, 1.6), (20, 11, 2), (40, 10, 2), (66, 9, 1.6)],
]
LEGS = [
    [(13, 50, 5), (14, 43, 3.9), (11, 33, 3.4), (15, 23, 3.1), (12, 14, 2.8), (6, 8, 2.4)],
    [(15, 24, 2.7), (21, 16, 2.3), (27, 9, 2)],
    [(55, 50, 5.2), (53, 42, 4.2), (57, 31, 3.5), (54, 21, 3.1), (58, 13, 2.7), (63, 8, 2.2)],
    [(54, 22, 2.6), (47, 15, 2.2), (41, 9, 1.8)],
    [(56, 33, 1.9), (61, 27, 1.5), (60, 19, 1.2), (65, 13, 0.8)],
]
TWIG = [[(13, 26, 1.1), (9, 20, 0.8), (6, 13, 0.6)], [(10, 22, 0.8), (5, 23, 0.6)]]
TOES = [
    [(12, 45, 2.8), (7, 48, 2), (1, 50, 1.2)], [(15, 46, 2.6), (20, 48, 1.8), (25, 50, 1)],
    [(53, 45, 2.6), (47, 48, 1.8), (43, 50, 1)], [(57, 46, 2.6), (62, 48, 1.8), (67, 50, 1.1)],
]
# each board's left end, how long, how far its face hangs down, its shade
BOARDS = [(0, 15, 5, 1), (16, 13, 6, 2), (30, 17, 5, 1), (48, 9, 7, 2), (58, 10, 5, 1)]


def boards(values, rng):
    for left, long, thick, body in BOARDS:
        grain = rng.integers(2, max(3, long - 3), 3)
        for x in range(left, left + long):
            foot = 1 + thick - int((x == left or x == left + long - 1) and rng.random() < 0.6)
            for y in range(1, foot + 1):
                tone = 0 if y == 1 else body if y < 4 else body + 1 if y < foot else 4
                tone += int(x >= left + long - 2) + int(y == 3 and any(at <= x < at + 4 for at in grain))
                dot(values, x, y, WOOD[min(4, tone)])

            dot(values, x, foot + 1, WOOD[5])

        dot(values, left + long, 2, WOOD[5])
        for y in range(3, thick + 1):
            dot(values, left + long, y, WOOD[5])

    # a nail of each board's own, and where one has split
    for x, y in ((3, 3), (12, 3), (19, 3), (33, 3), (44, 3), (51, 3), (61, 3)):
        dot(values, x, y, WOOD[5])

    for step in range(6):
        dot(values, 34 + step, 4 + (step > 3), WOOD[4])


def tied(values, x, rng):
    """four turns of bark rope over the board's face and under the root, one loose end"""
    for turn in range(4):
        for y in range(1, 13):
            lean = round(y * 0.22)
            tone = 0 if y < 5 and turn != 3 else 2 if y > 9 or turn == 3 else 1
            dot(values, x + turn + lean, y, ROPE[tone] if turn % 2 == 0 or y % 3 else ROPE[2])

    for step in range(int(rng.integers(5, 9))):
        dot(values, x + 4 + (step > 2) + (step > 5), 12 + step, ROPE[1 if step < 4 else 2])


# a fig leaf from its stalk down to its point: lit side, rib, shaded side
LEAF_SHAPE = ('....aa.', '..aaab.', '.aaarbb', 'aaarbbc', 'aarbbc.', '.rbbc..', 'rcc....', 'c......')


def leaf(values, x, y, turn):
    for row, line in enumerate(LEAF_SHAPE):
        for column, mark in enumerate(line if turn < 0 else line[::-1]):
            if mark != '.':
                lit = 'arbc'.index(mark)
                dot(values, x + column, y + row, LEAF[{0: 1, 1: 0, 2: 2, 3: 3}[lit] if turn < 0 else {0: 2, 1: 0, 2: 1, 3: 3}[lit]])


def stage():
    rng = dice('sp-root-stage-64')
    out = layered(SIZE, 'root-stage', [(DEEP, FAR), (BARK, [*TOES, *TWIG]), (BARK, LEGS)])
    values = np.asarray(out).copy()
    # the boards' shade on the forks that carry them
    under = values[7:12]
    solid = under[..., 3] > 0
    under[solid, :3] = (under[solid, :3] * 0.62 + np.array(SHADE) * 0.38).astype(np.uint8)
    boards(values, rng)
    for x in (9, 59):
        tied(values, x, rng)

    for x, y, turn in ((1, 11, -1), (7, 15, -1), (0, 22, -1)):
        leaf(values, x, y, turn)

    return Image.fromarray(values, 'RGBA')


def main():
    made = {'sp-root-stage-64': stage()}
    looked(made, 12, (168, 180, 132, 255))
    if not only_looking():
        save(made['sp-root-stage-64'], 'sp-root-stage-64', 'decks')

    print(made['sp-root-stage-64'].size)


if __name__ == '__main__':
    main()
