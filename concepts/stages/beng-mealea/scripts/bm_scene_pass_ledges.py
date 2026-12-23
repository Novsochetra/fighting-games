"""What the raiders' and the hero's upper road is made of: what is left of a cornice, on its corbels, broken
at both its ends, its underside ragged and hung with roots. Drawn as light, so the hall and the hoist's shaft
each paint it in their own."""
import numpy as np

from bm_kit_matter import noise
from bm_props_lines import grow
from bm_props_matter import blank

TOP, UNDER = 8, 7


def slab(out, left, right, top, seed, joints=(26, 41)):
    """A course of worn paving over a course of rough stone, in stones of uneven length: the upper one lies
    `TOP` deep, the lower one is stepped in at both its ends and ragged below."""
    random = np.random.default_rng(seed)
    grain = noise((out.width, out.height), (7, 2), seed)
    ragged = (2.6 * noise((max(out.width, 16), 16), (6, 16), seed + 1)[0][:out.width]).round().astype(int)
    for course, (first, deep, base) in enumerate(((top, TOP, 0.62), (top + TOP, UNDER, 0.4))):
        inset = course * 5
        x = left + inset + (int(random.integers(1, 5)) if course else 0)
        last = right - inset - (int(random.integers(1, 5)) if course else 0)
        while x < last:
            end = min(last, x + int(random.integers(*joints)))
            end = last if last - end < 9 else end
            stone(out, grain, (x, end, first, deep), base + random.uniform(-0.06, 0.06), ragged if course else None)
            x = end

    return out


def stone(out, grain, box, base, ragged):
    left, right, top, deep = box
    for x in range(left, right):
        foot = top + deep + (ragged[x] if ragged is not None else 0)
        for y in range(top, foot):
            down = (y - top) / deep
            light = base + 0.2 * (down < 0.2) - 0.22 * (down > 0.75) - 0.1 * (x > right - 4) + 0.1 * (x < left + 2) + 0.1 * grain[y, x]
            out.light[y, x], out.ink[y, x] = np.clip(light, 0.08, 0.98), 'slate'

        out.light[foot - 1, x] = 0.05

    if ragged is None:
        # the lip: worn round, bright where feet have been
        out.light[top, left + 1:right - 1] = 0.9
        out.light[top + 1, left:right] = 0.78
        out.light[top + 3, left:right] = 0.36
        out.light[top, [left, right - 1]] = 0.6

    out.light[top + 1:top + deep, right - 1] = 0.07


def corbel(out, x, top, wide=13, tall=17, seed=1):
    """Three stones, each set back under the last, that carry the ledge out from the wall."""
    grain = noise((out.width, out.height), (6, 3), seed)
    for i, (inset, rows) in enumerate(((0, 6), (2, 6), (4, tall - 12))):
        first, last = x - wide // 2 + inset, x + wide // 2 + 1 - inset
        for y in range(top, top + rows):
            for column in range(first, last):
                light = 0.5 - 0.05 * i + 0.24 * (y == top) + 0.12 * (column < first + 2) - 0.2 * (column > last - 4) + 0.1 * grain[y, column]
                out.light[y, column], out.ink[y, column] = np.clip(light, 0.08, 0.9), 'slate'

        out.light[top + rows - 1, first:last] = 0.06
        out.light[top:top + rows, last - 1] = 0.06
        top += rows

    return out


def moss(out, seed, much=0.2):
    """In the joints and over the lip, a dash at a time."""
    random = np.random.default_rng(seed)
    solid = ~np.isnan(out.light)
    tops = solid & ~np.roll(solid, 1, 0)
    for y, x in np.argwhere(tops):
        if random.random() < much * (0.35 + (np.sin(x * 0.21 + seed) > 0.45)):
            deep = int(random.integers(1, 4))
            rows = slice(y, min(out.height, y + deep))
            here = solid[rows, x]
            out.ink[rows, x] = np.where(here, 'moss', out.ink[rows, x])
            out.light[rows, x] = np.where(here, random.uniform(0.5, 0.85), out.light[rows, x])

    return out


def ledge(width, tall, corbels, seed, hung=()):
    """A length of it `width` wide, its walk line on row 1 of the picture, its ends broken off."""
    out = blank(width, tall)
    for x, long, thick in hung:
        way = ((x, TOP + 3), (x + 2, TOP + long * 0.45), (x - 2, TOP + long * 0.75), (x + 1, TOP + long))
        grow(out, way, (thick, 1), seed + x, base=0.5)

    for x in corbels:
        corbel(out, x, 1 + TOP + UNDER - 2, seed=seed + x)

    slab(out, 0, width, 1, seed)

    return moss(out, seed + 5)
