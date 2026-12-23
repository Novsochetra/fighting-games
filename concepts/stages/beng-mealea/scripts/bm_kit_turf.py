"""What grows along a walk line, painted for its road: mats that lie on the edge and hang over it in locks, none
like the one before, with bare stretches between them, and the sheets of moss on single stones."""
import numpy as np

from bm_kit_matter import noise
from bm_kit_rubble_blocks import window


def locks_of(wide, deep, random):
    """How far each column of a mat hangs: locks two to five pixels wide, side by side, one of them long now and
    then, shorter toward the mat's ends."""
    out, x = np.zeros(wide), 0
    while x < wide:
        broad = int(random.integers(2, 6))
        long = random.uniform(*deep) * (1.6 if random.random() < 0.16 else 1)
        turn = np.abs((np.arange(broad) + 0.5) / broad * 2 - 1)
        out[x:x + broad] = (long * (1 - turn ** 2 * 0.6))[:wide - x]
        x += broad

    ends = np.minimum(np.arange(wide), np.arange(wide)[::-1]) + 1

    return np.minimum(out, ends * 1.6 + 1)


def mats_of(edge, spec, random):
    """The mats of one walk line as (first column, how wide); between them its stones lie bare."""
    out, x = [], edge.left - int(random.integers(0, 6))
    while x < edge.right:
        wide = int(random.integers(*spec['wide']))
        out.append((max(x, edge.left), min(x + wide, edge.right) - max(x, edge.left)))
        x += wide + int(random.integers(*spec['bare']))

    return [(first, wide) for first, wide in out if wide > 3]


def mat(tones, place, wide, spec, random):
    """One mat, `place` its first column and the row of the walk line: lit where it bends over the edge, darker
    lock by lock as it hangs, the last pixel of each the darkest."""
    left, top = place
    hangs = np.round(locks_of(wide, spec['deep'], random)).astype(int)
    own = random.uniform(-0.25, 0.25)
    for i, long in enumerate(hangs):
        rows = np.arange(top, top + 2 + long)
        share = (rows - top) / max(6.0, long + 1)
        step = np.where((np.diff(hangs, append=0)[i] < 0) & (rows - top > 2), 0.9, 0)
        out = spec['light'] + own - share * spec['falls'] - step + random.uniform(-0.35, 0.35, len(rows))
        out[-1] = 0.7
        tones[rows, (left + i) % tones.shape[1]] = out


def mats(ground, spec, seed, only=lambda edge: True):
    random = np.random.default_rng(seed)
    tones = np.full(ground.solid.shape, np.nan)
    for edge in ground.tops:
        for first, wide in mats_of(edge, spec, random) if only(edge) else ():
            mat(tones, (first, edge.y), wide, spec, random)

    return np.where(ground.solid, tones, np.nan)


def upper_edge(mine):
    """The first row of a stone in each of its columns, -1 where it has none."""
    return np.where(mine.any(0), mine.argmax(0), -1)


# where a sheet lies on its stone, as (from, to) shares of its width, and which end of it runs down the joint
SHEETS = ((0, 0.45, -1), (0.5, 1, 1), (0, 1, 1), (0.2, 0.75, 0), (0, 0.8, -1), (0.35, 1, 0))


def sheet(tones, mine, corner, kind, spec, random):
    """Moss as a thin skin along the upper edge of one stone: uneven, gone in places, never a line; at one of its
    ends it runs down the joint. `corner` is the first row and column of the stone's window in the wall."""
    tops = upper_edge(mine)
    columns = np.flatnonzero(tops >= 0)
    share, last, runs = SHEETS[kind]
    first, past = columns[0] + round(share * len(columns)), columns[0] + round(last * len(columns))
    past = min(past, first + 20) if runs <= 0 else past
    first = max(first, past - 20)
    seed = int(random.integers(9999))
    skin = np.round(1.2 + noise((64, 16), (4, 5), seed)[0] * 1.9).astype(int)
    drip = {past - 1 - i if runs > 0 else first + i: share for i, share in enumerate((1, 0.7, 0.35))}
    long = random.uniform(*spec['runs']) * (runs != 0)
    for i, column in enumerate(range(first, past)):
        top = tops[column] if column < len(tops) else -1
        deep = max(skin[i % 64], round(long * drip.get(column, 0)))
        if top < 0 or deep < 1:
            continue

        for down in range(-1 if skin[i % 64] > 2 else 0, deep):
            row, at = (top + down + corner[0]) % len(tones), (column + corner[1]) % tones.shape[1]
            lit = spec['light'] - max(down, 0) * 0.8 - (i % 5 == 3) * 0.7 + random.uniform(-0.6, 0.4)
            tones[row, at] = 1.0 if down == deep - 1 and deep > 1 else lit


def sheets(heap, spec, seed):
    """Sheets on some of the great blocks, where the wall is wet; the others are clean."""
    field = heap.field
    height, width = field['stone'].shape
    random = np.random.default_rng(seed)
    wet = noise((width, height), spec['patch'], seed)
    tones = np.full((height, width), np.nan)
    names = [one for kind in ('behind', 'great', 'placed') for one in heap.names[kind]]
    for i, one in enumerate(names):
        block = field['blocks'][one]
        if wet[int(block[1]) % height, int(block[0]) % width] + random.uniform(-0.4, 0.4) < spec['dry']:
            continue

        x, y, into = window(block, (width, height), 2)
        mine = field['stone'][into] == one
        if mine.any(0).sum() > 8:
            sheet(tones, mine, (y[0, 0], x[0, 0]), (i * 5 + int(random.integers(2))) % len(SHEETS), spec, random)

    return tones


def shade_under(green, deep=2, much=1.7):
    """What a mat keeps the light off: a dark line under it and a softer one under that, each a flat step."""
    solid, out = ~np.isnan(green), np.zeros(green.shape)
    for step in range(deep, 0, -1):
        out[np.roll(solid, step, 0) & ~solid] = much - (step - 1) * 0.8

    return out
