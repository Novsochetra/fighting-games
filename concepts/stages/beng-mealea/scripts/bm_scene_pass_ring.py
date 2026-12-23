"""The cornice that runs round the head of the hoist's hall, for the hall's wall and for the shaft over it: courses of
the hall's own stones, broken off one by one at both its ends, and under them what still hangs: stones that have let
go of each other, with roots that have come through between them.
"""
import numpy as np

from bm_props_lines import grow
from bm_props_matter import blank, cropped, lay
from bm_scene_pass_cellar import stone
from bm_scene_pass_parts import lipped
from bm_scene_pass_roots import curtain
from bm_scene_pass_stone import wall

# where it lies in the hoist's shaft (its offset in the zone is 768 more), and how tall it is
RING_LEFT, RING_WIDE, RING_TALL = 196, 232, 40
IN_ZONE = 768
DEEPEST = (17, 26, 38)
# the roll along its top, off the painted wall, and how much of that is gone at the left and at the right
ROLL = 0, 14, 9, 3
# its plain courses: their rows, what is gone of each at both ends, how long its stones are at the least and the most
COURSES = ((14, 25, 0, 8, 19, 38), (25, 40, 6, 0, 11, 30))


def coursed(out, rows, ends, sizes, seed, base):
    """A course of stones from end to end, no two of one length or tone."""
    random = np.random.default_rng(seed)
    x, last = ends[0], out.width - ends[1]
    while x < last:
        wide = int(random.integers(*sizes))
        right = last if last - x - wide < sizes[0] * 0.6 else x + wide
        sunk = int(random.integers(0, 3)) if x > ends[0] else 0
        out.light[rows[0]:rows[1], x:right], out.ink[rows[0]:rows[1], x:right] = 0.05, 'slate'
        stone(out, (x, rows[0] + sunk, right, rows[1]), base + float(random.choice((-0.09, -0.03, 0.02, 0.09))) - 0.04 * sunk, int(random.integers(99)))
        # a corner of it has gone, now and then
        if random.random() < 0.4:
            bite = int(random.integers(2, 5))
            for down in range(bite):
                out.light[rows[1] - 1 - down, right - 1 - bite + down:right] = 0.06

        x = right

    return out


def ringed(width=RING_WIDE):
    """A roll, off a part of the wall no root crosses, and two courses under it."""
    whole = wall('pass-back', base=0.44, bite=0.9)
    band = cropped(whole, (6, 10, 6 + 196, 10 + RING_TALL))
    columns = np.concatenate([np.arange(196), np.arange(20, 20 + width)])[:width]
    band.light, band.ink = band.light[:, columns], band.ink[:, columns]
    top, foot, left, right = ROLL
    band.light[foot:], band.ink[foot:] = np.nan, ''
    for gone in (slice(0, left), slice(width - right, width)):
        band.light[top:foot, gone], band.ink[top:foot, gone] = np.nan, ''

    band.light[top:foot, left], band.light[top:foot, left + 1], band.light[top:foot, width - right - 1] = 0.05, 0.72, 0.05
    for i, (first, last, *ends, least, most) in enumerate(COURSES):
        coursed(band, (first, last), ends, (least, most), 31 + i, 0.42 - 0.05 * i)

    return lipped(band)


# what still hangs under it: how deep its stones come down along it, the rows of its courses, and where roots have come
# through as (left, wide, tall, strands, seed)
SAG, TIERS, DEEP = ((0, 8), (22, 15), (52, 24), (84, 13), (104, 9), (142, 31), (172, 21), (196, 27), (232, 8)), ((0, 11), (11, 21), (21, 31)), 34
THROUGH = ((14, 30, 58, ((12, 50, 3),), 51), (126, 40, 76, ((20, 72, 4),), 57), (196, 30, 60, ((12, 52, 3),), 63))


def corbels(width=RING_WIDE):
    """The courses under the cornice, let go stone by stone, and the row each of their columns ends on."""
    random = np.random.default_rng(23)
    out = blank(width, DEEP + 60)
    for tier, (top, foot) in enumerate(TIERS):
        x = int(random.integers(2, 7)) + 5 * tier
        while x < width - 8:
            wide = int(random.integers(9, 21))
            right = min(x + wide, width)
            if np.interp((x + right) / 2, *zip(*SAG)) > (top + foot) / 2 + random.integers(-3, 4):
                last = foot + int(random.integers(-1, 3))
                stone(out, (x, top, right, last), 0.22 + 0.04 * tier + 0.07 * random.random(), int(random.integers(99)))
                chipped(out, (x, right, last), random)

            x = right

    solid = ~np.isnan(out.light)
    feet = np.where(solid.any(0), out.height - solid[::-1].argmax(0), 0)

    return out, feet


def chipped(out, box, random):
    """Both lower corners of a stone, off by as much as chance has it, and a dark line where they broke."""
    left, right, foot = box
    for side in (-1, 1):
        bite = int(random.integers(1, 5))
        for down in range(bite):
            cut = slice(left, left + bite - down) if side < 0 else slice(right - bite + down, right)
            out.light[foot - 1 - down, cut], out.ink[foot - 1 - down, cut] = np.nan, ''
            edge = left + bite - down if side < 0 else right - bite + down - 1
            out.light[foot - 1 - down, min(edge, out.width - 1)] = 0.06


def gripping(out, strands, feet, left, seed):
    """What of every strand is behind the stones is not seen. Where a thick one comes out it is thicker, and a root of
    it goes back up over the face of its stone, to one side or the other."""
    rows = np.arange(out.height)[:, None]
    ends = feet[np.clip(np.arange(out.width) + left, 0, len(feet) - 1)]
    behind = rows < ends[None] - 1
    out.light[behind], out.ink[behind] = np.nan, ''
    random = np.random.default_rng(seed)
    for i, (start, _, thick) in enumerate(strands):
        # where it is by now, as it has wandered behind them
        below = np.flatnonzero(out.ink[int(ends[start]) + 1] == 'root')
        if thick < 3 or not len(below):
            continue

        x = int(below[np.abs(below - start).argmin()])
        foot, side = int(ends[x]), random.choice((-1, 1))
        over, up = side * random.uniform(4, 8), random.uniform(6, 11)
        grow(out, ((x + over, foot - up), (x + over * 0.7, foot - up * 0.4), (x + side * 0.8, foot + 1), (x, foot + 6)), (1.2, thick), seed + 9 * i, press=False)
        grow(out, ((x, foot - 2), (x, foot + 3), (x, foot + 8)), (thick + 1.4, thick), seed + 9 * i + 5, press=False)

    return out


def hung():
    """The corbels with the roots that come out between them."""
    out, feet = corbels()
    for left, wide, tall, strands, seed in THROUGH:
        lay(out, gripping(curtain(wide, tall, strands, seed), strands, feet, left, seed), left, 0)

    return out

