"""The lip of the old floor in the Rubble Field: whoever fights down there has to see at a glance where he stands. Moss and
worn paving by turns along every level a foot walks on, in the day whatever hangs over it, a dark line under them; where a
lamp or a beam reaches it the moss is gold."""
import numpy as np

from bm_kit_matter import noise
from bm_scene_field_bed import MATS

# a stretch of moss and one of bare paving, the shortest and the longest
MOSS, PAVED = (13, 31), (7, 17)
MOSSY, WORN = (0.84, 0.74, 0.56, 0.4, 0.3), (6.6, 5.4, 4)
GOLD = 0.16


def levels(rows):
    """Each run of one level as (its first column, past its last, its row)."""
    ends = [0, *(np.flatnonzero(np.diff(rows)) + 1), len(rows)]

    return [(first, last, int(rows[first])) for first, last in zip(ends, ends[1:])]


def laid(first, last, random):
    """Moss and paving in turn from end to end, moss at both."""
    out, at, moss = [], first, True
    while at < last:
        end = at + int(random.integers(*(MOSS if moss else PAVED)))
        end = last if last - end < 9 else end
        out.append((at, end, moss))
        at, moss = end, not moss

    return out


def lipped(bed, rows, dry, gold, seed):
    """`rows`: the walk line on every column of the bed, zone's rows. `dry`: where there is a floor to see. `gold`: the
    zone's columns lit for themselves, (middle, how far to each side)."""
    random = np.random.default_rng(seed)
    swell = noise((max(16, len(rows)), 16), (7, 16), seed)[0]
    column = np.arange(len(rows)) + bed.at[0]
    lit = np.any([np.abs(column - middle) < reach + 5 * swell for middle, reach in gold], 0)
    for first, last, level in levels(rows):
        for start, end, moss in laid(first, last, random):
            for x in range(start, end):
                if dry[x]:
                    strip(bed, x, level - bed.at[1], moss, min(x - start, end - 1 - x), swell[x], lit[x])

    return bed


def strip(bed, x, y, moss, inward, swell, lit):
    """One column of it: `inward` is how far it is from the end of its stretch."""
    thick = min(2 + inward // 2, round(3.6 + swell * 1.3)) if moss else 2 + (swell > 0.2)
    tones, scale, mat = (MOSSY, 6, 'leaf') if moss else (WORN, 1, 'stone')
    for step in range(thick):
        if y + step < bed.size[1]:
            tone = tones[min(step, len(tones) - 1)] + (GOLD if lit and moss else 0.6 if lit else 0)
            # where it swells its top takes the day whole
            tone += 0.1 if moss and step == 0 and swell > -0.25 else 0
            bed.tone[y + step, x], bed.mat[y + step, x] = min(tone, 1 if moss else 7) * scale, MATS.index(mat)

    if y + thick < bed.size[1]:
        bed.tone[y + thick, x], bed.mat[y + thick, x] = 0.4, MATS.index('stone')

