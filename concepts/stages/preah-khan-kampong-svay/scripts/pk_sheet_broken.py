"""Where a ceiling of blocks has broken: clusters of whole stones that narrow downward, for a kit's fringe."""
import numpy as np

from pk_sheet import clear, regions, solid
from pk_sheet_runs import over
from pk_sheet_stones import INK, framed, is_dark, rounded, toned

# how a cluster narrows: the share of its width each row of stones fills, and how tall the row is
SHAPES = [
    ((1, 9), (0.66, 7), (0.3, 5)),
    ((1, 8), (0.5, 7)),
    ((1, 8), (0.74, 7), (0.4, 6)),
    ((1, 7), (0.58, 8), (0.26, 5)),
]


def widths_of(room, random, wide):
    """Stones that fill a row, each a little different."""
    count = max(1, round(room / random.uniform(*wide)))
    cuts = np.linspace(0, room, count + 1)
    cuts[1:-1] += random.integers(-3, 4, count - 1)

    return np.diff(cuts.round().astype(int))


def cluster(mason, width, shape, tall, wide=(13, 18)):
    """Broken stones that narrow downward, each whole and squared as the wall's are, its line shared with the next."""
    random = mason.random
    out = clear(tall, width)
    y = 0
    for row, (share, height) in enumerate(shape):
        # a stone the strip has no room for would be cut across
        if y + height + 2 > tall:
            break

        room = min(width - 1, max(9, round(width * share)))
        x = int((width - 1 - room) * random.uniform(0.3, 0.7))
        for across in widths_of(room, random, wide):
            stone = mason.short[int(random.integers(len(mason.short)))]
            down = height - int(random.integers(0, 3))
            made = toned(mason.finished(stone, (across - 1, down), (x / width, 0.5)), 1 - 0.09 * row)
            hung = framed(rounded(made, 'bl br', (2, 1) if row else (1,)))
            at = np.s_[y:y + len(hung), x:x + hung.shape[1]]
            piece = hung[:out[at].shape[0], :out[at].shape[1]]
            out[at] = over(piece, out[at]) if row else piece
            x += across
        y += height

    return out


def in_dusk(run, dusk, haze):
    """The same stones again farther in, lost in the shade."""
    out = run.copy()
    rock = solid(out) & ~is_dark(out)
    out[rock, :3] += (dusk - out[rock, :3]) * haze

    return out


def plugged(run, most=40):
    """The small gaps between its stones closed with dusk, or specks of bright sky would show through them."""
    out = run.copy()
    air = ~solid(run)
    for left, top, right, bottom, count in regions(air):
        if count <= most and top > 0:
            spot = air[top:bottom, left:right]
            out[top:bottom, left:right][spot] = [*INK, 255]

    return out
