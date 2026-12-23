"""The course the camp's terrace stands on, over the bay that has opened under it: a roll, a row of whole lotus petals
and a roll again between two plain corner blocks. Its mouldings run on into the wall at its left, and at its right,
where the stair broke away, it ends stone by stone. One root has come down over it into the bay.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_buried.py
"""
import numpy as np

from bm_art import save
from bm_kit_matter import noise
from bm_props_lines import grow
from bm_props_matter import blank
from bm_scene_pass_cellar import stone
from bm_scene_pass_ledges import moss
from bm_scene_pass_stone import painted

WIDE, TALL = 104, 58
DEEP = 28
# the corner blocks: their columns, and how far each stands out over the course
CORNERS = ((20, 36), (84, 100))
# (rows, how light) of the course from its top: a roll, its fillet, the field of petals, the lower roll
ROLLS = ((0, 0.86), (1, 0.7), (2, 0.6), (3, 0.5), (4, 0.36), (5, 0.08), (6, 0.24), (21, 0.12), (22, 0.76), (23, 0.6), (24, 0.5), (25, 0.36), (26, 0.24), (27, 0.05))
FIELD = 6, 21
# whole petals, each as wide as the one beside it is not
PETALS = ((42, 11), (54, 12), (66, 11), (77, 10))
# how far each of its stones goes on at the left, past the corner, and stops at the right: (rows, from, to)
ENDS = (((0, 6), 3, 99), ((6, 13), 12, 101), ((13, 22), 8, 98), ((22, 28), 0, 95))


def petal(out, middle, wide):
    """One upright petal that comes to a point: a dark line, its left side in the light, a rib down its middle."""
    top, foot = FIELD[0] + 1, FIELD[1]
    for row in range(top, foot):
        up = (foot - 1 - row) / (foot - top - 1)
        half = wide / 2 * min(1, (0.82 + 0.5 * up) if up < 0.36 else ((1 - up) / 0.64) ** 0.55)
        for x in range(round(middle - half), round(middle + half) + 1):
            off = x - middle
            edge = abs(off) > half - 0.7
            tone = 0.14 if edge else 0.86 if off < -half + 2 else 0.4 if off > half - 2.4 else 0.62 - 0.1 * (up < 0.3)
            out.light[row, x], out.ink[row, x] = tone - 0.16 * (abs(off) < 0.6 and up > 0.2 and not edge), 'slate'


def course():
    out = blank(WIDE, TALL)
    grain = noise((WIDE, DEEP), (7, 2), 12)
    out.light[:DEEP], out.ink[:DEEP] = 0.26, 'slate'
    for row, light in ROLLS:
        out.light[row] = light + 0.08 * grain[row]

    # small ones behind, then the great ones before them
    for (left, _), (right, _) in zip(PETALS, PETALS[1:]):
        middle = (left + right) // 2
        out.light[FIELD[0] + 5:FIELD[1], middle - 1:middle + 2] = 0.42
        out.light[FIELD[0] + 4, middle] = 0.5

    for middle, wide in PETALS:
        petal(out, middle, wide)

    for i, (first, last) in enumerate(CORNERS):
        stone(out, (first, 0, last, DEEP), 0.5 - 0.05 * i, 31 + i)
        out.light[0, first:last - 1], out.light[1, first:last - 1] = 0.9, 0.74

    # its joints, none under another
    for row, foot, column in ((0, 6, 61), (22, 28, 49), (22, 28, 72), (0, 6, 12)):
        out.light[row:foot, column], out.light[row:foot, column + 1] = 0.07, 0.72

    return out


def broken_at_its_ends(out):
    for (top, foot), first, last in ENDS:
        rows = slice(top, foot)
        out.light[rows, :first], out.ink[rows, :first] = np.nan, ''
        out.light[rows, last:], out.ink[rows, last:] = np.nan, ''
        out.light[rows, last - 1] = 0.12
        out.light[rows, first] = 0.7
        if last < 100:
            out.light[top, last - 6:last - 1] = 0.84

    # a chip off the last petal and a crack that goes on from it through the lower roll
    for row, column in enumerate((70, 70, 71, 71, 70, 69, 69, 68, 69, 69, 70, 71)):
        out.light[row + 16, column], out.light[row + 16, column - 1] = 0.06, 0.8

    return out


def buried():
    out = moss(broken_at_its_ends(course()), 5, much=0.35)
    for points, thick, seed in ((((27, 0), (31, 11), (25, 24), (31, 38), (27, 56)), (4, 1.4), 3), (((29, 12), (37, 22), (39, 34), (45, 46)), (2.2, 1), 4)):
        grow(out, points, thick, seed, base=0.5)

    return out


if __name__ == '__main__':
    print(save(painted(buried()), 'backdrops/beng-mealea/dress/pass-buried.png', most=40))
