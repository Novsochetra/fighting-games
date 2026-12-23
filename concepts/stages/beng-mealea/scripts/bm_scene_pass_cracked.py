"""The one pilaster of the gallery that is giving way, between the tall door and the broken cornice: cracked through
aslant, what is over the crack two pixels out of line, a corner of it gone so that the rough stones of its core show,
and under that the stain of the wet that comes down it, with moss where the wet stays.
"""
import numpy as np

from bm_kit_matter import noise
from bm_scene_pass_parts import LEFT

# its columns in the zone, the rows it is seen on, and the row the crack starts and ends on
SPAN, ROWS, CRACK = (316, 342), (40, 182), (88, 110)
SLIPPED = 2
# the hole in it, on its right: how far in and how far down it goes, row by row from its top
HOLE = (2, 5, 4, 7, 6, 6, 9, 8, 8, 5, 6, 4, 4, 2)
# the stain: where it starts, and how wide it is at its head and at its foot
STAIN, WIDTHS = 331, (5, 15)


def crack_rows():
    """The row the crack is on in every column of the pilaster."""
    wide = SPAN[1] - SPAN[0]
    jag = np.repeat(np.random.default_rng(4).integers(-2, 3, wide // 3 + 1), 3)[:wide]

    return (np.linspace(*CRACK, wide) + jag).round().astype(int)


def slipped(out, rows):
    """What is over the crack moved aside, the dark of the crack, and the light on its lower lip."""
    first, last = SPAN[0] - LEFT, SPAN[1] - LEFT
    before = out.light.copy(), out.ink.copy()
    for i, x in enumerate(range(first, last)):
        over = np.s_[ROWS[0]:rows[i]]
        out.light[over, x], out.ink[over, x] = before[0][over, x - SLIPPED], before[1][over, x - SLIPPED]
        out.light[rows[i], x], out.light[rows[i] + 1, x] = 0.05, 0.1 if i % 7 < 3 else 0.62
        out.light[rows[i] + 2, x] = max(out.light[rows[i] + 2, x], 0.6)

    # the gap beside it opens toward the crack, a course at a time
    for y in range(rows[0] - 26, rows[0]):
        out.light[y, first + (y // 9) % 2] = 0.12

    for at, lean, long in ((7, 1, 17), (19, -1, 11)):
        x, y = first + at, rows[at] + 2
        for step in range(long):
            x += lean * (step % 3 == 0)
            out.light[y + step, x], out.light[y + step, x - 1] = 0.12, max(out.light[y + step, x - 1], 0.56)


def holed(out, rows):
    """The corner that has fallen out: its core of small stones in the shade, its broken edge in the light."""
    last = SPAN[1] - LEFT
    core = noise((16, 24), (4, 3), 9)
    top = rows[-1] - 5
    for down, deep in enumerate(HOLE):
        for x in range(last - deep, last):
            joint = (down % 5 == 4) or (x + down // 5 * 3) % 6 == 0
            out.light[top + down, x], out.ink[top + down, x] = 0.16 if joint else 0.36 + 0.08 * core[down, last - x], 'damp'

        out.light[top + down, last - deep] = 0.06
        out.light[top + down, last - deep - 1] = 0.7

    out.light[top + len(HOLE), last - 9:last] = 0.68


def stained(out, rows):
    """Wet out of the crack: darker and greener than dry stone, its rim pale with lime, moss on what sticks out."""
    middle = STAIN - LEFT
    start = rows[STAIN - SPAN[0]] + 3
    wander = noise((16, 200), (16, 21), 13)[:, 3] * 2.4
    rim = noise((64, 200), (3, 4), 17)
    for y in range(start, ROWS[1]):
        share = (y - start) / (ROWS[1] - start)
        half = np.interp(share, (0, 0.2, 1), (WIDTHS[0] * 0.4, WIDTHS[0] * 0.8, WIDTHS[1] * 0.5)) + rim[y - start, 5]
        for x in range(round(middle + wander[y - start] - half), round(middle + wander[y - start] + half) + 1):
            edge = abs(x - middle - wander[y - start]) > half - 1.2
            light = out.light[y, x]
            if np.isnan(light) or light < 0.16:
                continue

            mossy = share > 0.55 and light > 0.5 and rim[y - start, (x - middle) % 64] > 0
            out.ink[y, x] = 'moss' if mossy else 'damp'
            out.light[y, x] = light + 0.09 if edge else light - 0.09


def cracked(out):
    rows = crack_rows()
    slipped(out, rows)
    stained(out, rows)
    holed(out, rows)

    return out
