"""How a thing goes into the moat: the water comes round its foot in a shallow bow, a torn ring of foam on
it, and under that lies what stands over it upside down, in its own colours gone half into the water's and
broken open by more and more ripples the deeper it goes."""
import numpy as np

from bm_kit_matter import noise
from bm_scene_crossing_parts import WATERS, parts_of, picture

# how much of a thing's own colour is left in its likeness: (as far down as this row, the share, the water's step)
LIKENESS = ((3, 0.4, 1), (8, 0.56, 2), (14, 0.46, 2), (99, 0.36, 3))


def feet(solid, line, gap=2):
    """(first column, past its last) of everything that goes in at the row `line`."""
    seen = np.flatnonzero(solid[line - 1])
    if not len(seen):
        return []

    breaks = np.flatnonzero(np.diff(seen) > gap)

    return list(zip(seen[np.r_[0, breaks + 1]], seen[np.r_[breaks, -1]] + 1))


def water_rows(wide, runs, line):
    """The row the water stands on at every column: lower in the middle of a foot than at its two sides."""
    rows = np.full(wide, line)
    for first, last in runs:
        across = (np.arange(first, last) + 0.5 - (first + last) / 2) / ((last - first) / 2 + 0.6)
        rows[first:last] += np.round(min(3, 1 + (last - first) / 16) * np.sqrt(1 - across ** 2)).astype(int)

    return rows


def likeness(rgb, solid, rows, seed):
    """Every column mirrored in its own water row, each row of it slipped a little to a side."""
    tall, wide = solid.shape
    out, seen = np.zeros_like(rgb), np.zeros_like(solid)
    down = np.arange(tall)[:, None] - rows[None]
    source = np.clip(rows[None] - 1 - down, 0, tall - 1)
    column = np.arange(wide)[None]
    under = down >= 0
    seen[under] = solid[source, np.broadcast_to(column, source.shape)][under]
    for until, share, step in reversed(LIKENESS):
        part = under & (down < until)
        out[part] = (rgb[source, np.broadcast_to(column, source.shape)] * share + WATERS[step] * (1 - share))[part]

    slips = np.round(np.sin(np.arange(tall) * 1.15 + seed) * np.clip((np.arange(tall) - rows.min()) / 6, 0, 1.7)).astype(int)
    for row in range(rows.min(), tall):
        out[row], seen[row] = np.roll(out[row], slips[row], axis=0), np.roll(seen[row], slips[row])

    ripple = noise((max(24, wide), max(24, tall)), (10, 1.6), seed)[:tall, :wide] * 0.5 + 0.5

    return out, seen & (ripple > down / 26 + 0.08)


def ring(rgb, solid, run, rows, seed):
    """The foam round one foot: bright where the sun comes on it, two arms of it out on the water, and an
    older ring round that, in pieces."""
    random, wide = np.random.default_rng(seed + int(run[0])), rgb.shape[1]
    first, last = run
    arm = 2 + min(3, (last - first) // 9)
    for down, reach, often, tones in ((0, arm - 1, 0.86, (7, 6)), (2, arm + 2, 0.5, (6, 5))):
        x = first - reach
        while x < last + reach:
            long = int(random.integers(3, 6 + (last - first) // 6))
            for column in range(max(0, x), min(wide, x + long, last + reach)):
                row = (rows[column] if first <= column < last else rows[first] if column < first else rows[last - 1]) + down
                if random.uniform() < 0.98 and row < rgb.shape[0] and often > (hash((x, down)) % 97) / 97:
                    rgb[row, column] = WATERS[tones[0 if column < first + (last - first) * 0.6 else 1]]
                    solid[row, column] = True

            x += long + int(random.integers(1, 3 + down))


def drowned(image, line, seed):
    """`image`, which goes on down under the row `line`, standing in the moat there."""
    rgb, solid = parts_of(image)
    runs = feet(solid, line)
    rows = water_rows(image.width, runs, line)
    out, seen = likeness(rgb, solid, rows, seed)
    over = np.arange(image.height)[:, None] < rows[None]
    out[over], seen[over] = rgb[over], solid[over]
    for run in runs:
        ring(out, seen, run, rows, seed)

    return picture(out, seen)
