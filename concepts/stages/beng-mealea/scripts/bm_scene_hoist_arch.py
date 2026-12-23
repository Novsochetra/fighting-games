"""Where the climb had nothing but stones: a door of the temple in the far wall of the hoist's shaft, walled up long ago.
Its lintel has since broken and its right half has slipped; over it the two great slabs that took the weight off it still
lean on each other, and the blue of the day comes through a crack behind them. On the far wall's own columns and rows
(bm_scene_hoist_wall.py), drawn as light.
"""
import numpy as np

from bm_kit_matter import noise
from bm_props_lines import grow
from bm_props_matter import cropped, lay
from bm_scene_pass_cellar import stone

# where the two slabs meet, the row they stand on, and how far from the middle their feet are
MIDDLE, HEAD, FEET, REACH = 104, 384, 442, 45
# how thick a slab is, up and down, and how far down its joint with the next stone of it lies
THICK, JOINTS = 19, (0.36, 0.7)
# the lintel: its rows, where it broke, and how far its right half came down
LINTEL, BROKE, SLIPPED = (442, 459), 99, 4
# how the crack goes down: (rows, how far aside, how wide), and what lies under it: (column, the row under it, how wide
# and tall, how light)
BREAK = ((3, -1, 3), (2, 0, 2), (4, 2, 1), (1, 1, 2), (3, -1, 2), (2, -2, 1), (5, -1, 1), (1, 1, 1))
CRUMBS = ((94, 506, 5, 3, 0.5), (101, 506, 3, 2, 0.42), (90, 506, 2, 1, 0.5), (106, 507, 4, 3, 0.4))
# the row of its sill, and which stones of the wall in it are gone: (course, column of 24)
SILL, GONE = 506, ((1, 4), (3, 3))
# the crack the day comes through, from its head down: (row, column, how wide)
CRACK = ((399, 106, 0.8), (406, 104, 1), (411, 107, 2), (417, 105, 1.4), (421, 101, 2.6), (429, 104, 3.4), (434, 100, 2.4), (441, 102, 4))
ROOTS = (
    (((110, 376), (106, 396), (113, 420), (109, 446), (115, 470), (110, 498)), (4, 1), 31),
    (((84, 402), (80, 424), (86, 448), (78, 470)), (3, 1), 33), (((113, 420), (124, 440), (122, 462), (130, 486)), (2.6, 1), 35),
)


def slabs(out, x, y):
    """The two that lean on each other: pale along their backs, in the shade under them."""
    grain = noise((out.width, out.height), (8, 4), 61)
    share = np.abs(x - MIDDLE) / REACH
    back = HEAD + share * (FEET - HEAD - THICK * 0.4)
    down = y - back
    mine = (share <= 1) & (down >= 0) & (down < THICK) & (y < FEET)
    left = x < MIDDLE
    light = np.where(left, 0.5, 0.42) + 0.13 * grain
    light = np.where(down < 3, np.where(left, 0.78, 0.66), light)
    light = np.where(down > THICK - 3, 0.2, light)
    light = np.where(down > THICK - 1.2, 0.06, light)
    for joint in JOINTS:
        light = np.where(np.abs(share + down * 0.006 - joint) < 0.012, 0.08, light)

    light = np.where(np.abs(x - MIDDLE + 0.5) < 1, 0.06, light)
    # what of the wall is over their backs is in their shade
    over = (share <= 1.04) & (down < 0) & (down > -4)
    out.light[over] *= 0.74
    out.light[mine] = light[mine]


def behind(out, x, y):
    """The hollow under them, the crack in it with the day behind, and what of that lies on the stones beside it."""
    share = np.abs(x - MIDDLE) / REACH
    inside = (y > HEAD + share * (FEET - HEAD - THICK * 0.4) + THICK - 1) & (y < FEET) & (share < 1)
    joints = (((y - HEAD) % 10) == 0) | (((x + 8 * ((y - HEAD) // 10)) % 19) == 0)
    rows = np.clip(y, CRACK[0][0], CRACK[-1][0])
    way, wide = (np.interp(rows, [each[0] for each in CRACK], [each[i] for each in CRACK]) for i in (1, 2))
    aside = np.abs(x - way) - wide / 2
    dark = np.where(joints, 0.1, 0.2 + 0.05 * noise((out.width, out.height), (6, 4), 63))
    lit = np.where(aside < 0, 0.92, np.where(aside < 1.1, 0.56, np.where(aside < 5, dark + 0.17, np.where(aside < 11, dark + 0.07, dark))))
    out.light[inside] = lit[inside]


def walled_up(out):
    """The doorway: courses of small blocks set back in it, two of them pushed out since, its jambs and its sill."""
    top, foot, random = LINTEL[1] + 1, SILL, np.random.default_rng(6)
    first, last = MIDDLE - 31, MIDDLE + 32
    out.light[top:foot, first:last] = 0.08
    for course, row in enumerate(range(top + 3, foot - 3, 10)):
        x = first
        while x < last:
            right = min(last, x + int(random.integers(11, 21)))
            right = last if last - right < 6 else right
            if (course, x // 24) not in GONE:
                stone(out, (x, row, right, row + 10 if foot - row > 13 else foot), 0.3 + 0.03 * course + float(random.uniform(-0.03, 0.03)), int(random.integers(99)))

            x = right

    for side, seed in ((-45, 20), (32, 40)):
        for i, (above, below) in enumerate(((0, 15), (15, 27), (27, foot - top + 1))):
            stone(out, (MIDDLE + side + i % 2, top + above, MIDDLE + side + 14, top + below), 0.5 - 0.03 * i, seed + i)

    for left, right, sunk, seed in ((-50, -21, 0, 3), (-21, 9, 1, 4), (9, 33, 0, 5), (33, 47, 2, 6)):
        stone(out, (MIDDLE + left, foot + sunk, MIDDLE + right, foot + 8), 0.5, seed)
        out.light[foot + sunk, MIDDLE + left:MIDDLE + right - 1] = 0.78
        out.light[foot + 8:foot + 12, MIDDLE + left + 2:MIDDLE + right] *= 0.7


def lintel(out):
    top, foot = LINTEL
    stone(out, (MIDDLE - 49, top, BROKE, foot), 0.52, 65)
    stone(out, (BROKE + 1, top + SLIPPED, MIDDLE + 50, foot + SLIPPED), 0.45, 66)
    for first, last, row in ((MIDDLE - 49, BROKE, top), (BROKE + 1, MIDDLE + 50, top + SLIPPED)):
        out.light[row, first:last - 1], out.light[row + 1, first:last - 1] = 0.84, 0.7
        # a groove along its front
        out.light[row + 9, first + 4:last - 4], out.light[row + 10, first + 4:last - 4] = 0.22, 0.6
        for down in range(5):
            out.light[foot + down + (row - top), first + down:last - down] *= 0.6 + 0.07 * down

    broken(out)


def broken(out):
    """The break: one crooked crack, never the same step twice, the edge right of it lit, a chip gone at its head and what
    fell out of it on the sill of the doorway."""
    top, foot = LINTEL[0], LINTEL[1] + SLIPPED
    row = top
    for long, step, wide in BREAK:
        for y in range(row, min(foot, row + long)):
            at = BROKE + step
            out.light[y, at:at + wide] = 0.05
            out.light[y, at + wide] = max(out.light[y, at + wide], 0.68)

        row += long

    for down, wide in enumerate((7, 5, 4, 2)):
        out.light[top + down, BROKE - wide:BROKE + 1] = 0.07
        out.light[top + down, BROKE - wide - 1] = 0.62

    for x, y, wide, tall, light in CRUMBS:
        out.light[y - tall:y, x:x + wide], out.light[y - tall, x:x + wide] = light, 0.8
        out.light[y - tall:y, x + wide] = 0.08


def arch(out):
    y, x = np.mgrid[0:out.height, 0:out.width].astype(float)
    behind(out, x, y)
    slabs(out, x, y)
    walled_up(out)
    lintel(out)
    for points, thick, seed in ROOTS:
        left, top = min(column for column, _ in points) - 16, min(row for _, row in points) - 6
        part = cropped(out, (left, top, max(column for column, _ in points) + 17, max(row for _, row in points) + 8))
        grow(part, [(column - left, row - top) for column, row in points], thick, seed, base=0.6)
        lay(out, part, left, top)

    return out
