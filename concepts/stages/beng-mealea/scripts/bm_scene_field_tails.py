"""The thin ends of the great tree's roots, drawn as lines: a limb of three pixels and less has no room for bark and a
dark edge both, and broke up into dots. Each has a lit side and a dark one all the way, and parts at its end to slip
between two stones; where a few come down together one bed of moss has grown over them."""
import numpy as np

from bm_kit_matter import noise

# where a root is no thicker than this to each side it is a line
THIN = 1.75


def parted(line):
    """A root's thick part, wide enough for bark, and its end."""
    thick = line[:, 2] >= THIN
    if thick.sum() <= 8:
        return None, line

    # the line starts a little up in the limb, so no gap shows between them
    return line[thick][::6], line[max(0, int(np.argmin(thick)) - 5):] if not thick.all() else None


def tail(light, line):
    """Row by row: two pixels in the day and a dark one, then one of each, down into the moss."""
    rows = np.arange(round(line[0, 1]), round(line[-1, 1]) + 1)
    columns = np.round(np.interp(rows, line[:, 1], line[:, 0])).astype(int)
    for i, (y, x) in enumerate(zip(rows, columns)):
        if 0 <= y < light.shape[0] and 1 < x < light.shape[1] - 3:
            stroke = (0.8, 0.56, 0.04) if i < len(rows) * 0.55 else (0.68, 0.04)
            light[y, x:x + len(stroke)] = stroke


def rooted(light, line):
    """Its end goes down between two stones, a side root no longer than a finger leaving it before: a pixel wide, dark
    only where the crack takes it."""
    x, y = round(line[-1, 0]), round(line[-1, 1])
    side = 1 if line[-1, 0] >= line[max(0, len(line) - 40), 0] else -1
    down = [(0, 1, 0.62), (side, 2, 0.6), (side, 3, 0.5), (2 * side, 4, 0.36), (2 * side, 5, 0.04), (3 * side, 5, 0.04)]
    for dx, dy, tone in (*down, (-side, -1, 0.56), (-2 * side, 0, 0.44), (-3 * side, 0, 0.04)):
        if 0 <= y + dy < light.shape[0] and 0 <= x + dx < light.shape[1]:
            light[y + dy, x + dx] = tone

    return light


def grown_over(moss, start, end, row, seed):
    """One bed of moss over a few of them: `row` is its middle, its edge as uneven as the stones under it."""
    y, x = np.mgrid[0:moss.shape[0], 0:moss.shape[1]]
    half = (end - start) / 2
    uneven = noise((max(16, moss.shape[1]), max(16, moss.shape[0])), (7, 3), seed)[:moss.shape[0], :moss.shape[1]]
    far = np.hypot((x - start - half) / half, (y - row - 0.8 * np.sin(x / 2.9 + seed)) / 3.1) + 0.34 * uneven
    tone = 0.86 - (y - row + 2.6) * 0.13 - 0.12 * ((x * 3 + y * 5) % 7 == 0)

    return np.where(far < 0.95, np.clip(tone, 0.2, 0.95), moss)
