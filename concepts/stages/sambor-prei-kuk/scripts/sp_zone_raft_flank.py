"""The side of the Old Moat's great trees that is turned from the sun. The painting ruled it straight and cut it off over
the foot: here it wanders as the trunk swells, carries a knot where a bough was lost, and runs out into a root that lies
over the ground, its back in the sky's light and its belly in the shade. And the shade a crown lays on it. Called by sp_zone_raft_trees.py.
"""
from dataclasses import dataclass

import numpy as np

BARK = [(50, 66, 80), (80, 88, 94), (122, 116, 104), (164, 150, 124), (200, 184, 148), (226, 212, 176)]
# how many columns of the trunk lie in the shade its far side makes, at the least and where a flute runs in
SHADED, FLUTED = 3, 5


@dataclass
class Flank:
    """rows count up from the trunk's foot. `bends`: (row, columns out from the painted side), highest first;
    `knot`: (row, columns in from the side); `roots`: (row it leaves the trunk, how far out it runs, how thick
    it ends), the furthest first"""
    top: int
    bends: list
    knot: tuple
    roots: list


def put(out, x, y, step):
    if 0 <= y < out.shape[0] and 0 <= x < out.shape[1]:
        out[y, x] = (*BARK[max(0, min(5, step))], 255)


def side_of(out, column, row):
    """the last column of the trunk on this row, from one that lies inside it"""
    x = column
    while x + 1 < out.shape[1] and out[row, x + 1, 3]:
        x += 1

    return x


def grain(x, y):
    # long flutes that slip a column every few rows, never level with the ones beside them
    return (x * 2 + (y + (x % 3) * 5) // 9) % 5


def shade_of(down, reach, x, y):
    """the tone so many columns in from the far side: the sky gives a little back along the very edge, then the
    deepest shade, then bark coming out of it flute by flute"""
    if down == 0:
        return 1 if y % 17 < 10 else 0

    if down >= reach - 1:
        return 2 if grain(x, y) > 1 else 1

    # furrows as long as a hand, each broken off at its own row
    return 1 if (x + (y + x % 4 * 6) // 17) % 3 == 0 or grain(x, y) == 4 else 0


def swelled(out, middle, flank):
    foot = out.shape[0] - 1
    rows, outs = zip(*[(foot - up, by) for up, by in flank.bends])
    painted = int(np.median([side_of(out, middle, y) for y in range(foot - flank.top + 12, foot - 30)]))
    for y in range(foot - flank.top, foot + 1):
        side = painted + round(float(np.interp(y, rows, outs)))
        out[y, side + 1:painted + 3] = 0
        # the shade's own edge comes and goes in long tongues, so it is no second ruled line
        tongue = (y * 7 // 13 + y // 23) % 9
        reach = SHADED + max(0, side - painted) + min(FLUTED, abs(tongue - 4) + (y // 5) % 2)
        for down in range(reach):
            put(out, side - down, y, shade_of(down, reach, side - down, y))

    return painted


def knotted(out, painted, flank):
    up, inward = flank.knot
    middle_y, middle_x = out.shape[0] - 1 - up, painted - inward
    for dy in range(-5, 6):
        for dx in range(-4, 5):
            far = (dx / 4.2) ** 2 + (dy / 5.2) ** 2
            if far > 1:
                continue

            lip = 3 if dx + dy < -2 else 2 if dx + dy < 2 else 1
            put(out, middle_x + dx, middle_y + dy, lip if far > 0.45 else 0 if dx < 1 or dy < 0 else 1)


def rooted(out, painted, root):
    """a root that leaves the trunk high and thin and lies down on the ground: a ridge of light along its back"""
    up, reach, thick = root
    foot = out.shape[0] - 1
    for along in range(reach + 4):
        x, share = painted - 4 + along, along / (reach + 3)
        back = foot - round(up * (1 - share) ** 2.1) - round(thick * (1 - share ** 3))
        for y in range(back, foot + 1):
            deep = y - back
            lit = 3 if deep == 0 and (x * 3) % 7 else 2 if deep == 1 else 1 if deep < 4 + grain(x, y) % 3 else 0
            put(out, x, y, lit)


def shaded_side(out, middle, flank):
    """`middle`: a column inside the trunk"""
    painted = swelled(out, middle, flank)
    for root in flank.roots:
        rooted(out, painted, root)

    knotted(out, painted, flank)


LEAF = ((0, -2), (-1, -1), (0, -1), (1, -1), (-2, 0), (-1, 0), (0, 0), (1, 0), (2, 0), (-1, 1), (0, 1), (0, 2))


def crown_shade(out, columns, rows, seed):
    """a low bough's shade across a trunk: it ends aslant, lower on the side away from the sun, in the shapes of leaves,
    three of them by themselves under it. `columns`: the trunk's first and last; `rows`: where the shade ends on each"""
    (left, right), (high, low) = columns, rows
    ys, xs = np.mgrid[0:out.shape[0], 0:out.shape[1]]
    rng = np.random.default_rng(seed + 50)
    edge = high + (low - high) * (xs - left) / (right - left)
    ragged = (xs // 2 * 5) % 9
    deep = np.where((ys < edge - 8 + ragged) & (ys > edge - 36 + 1.6 * ragged), 1, 0)
    deep += (ys < edge - 14 + ragged) & (ys > edge - 27 + 1.6 * ragged)
    spots = [(x, int(rng.integers(-5, 4))) for x in range(left, right + 1, 5)]
    spots += [(left + 3, 11), (right - 5, 15), (left + (right - left) // 2, 21)]
    for x, under in spots:
        for dx, dy in LEAF:
            deep[(xs == x + dx) & (ys == round(edge[0, x]) + under + dy)] = 1

    at = (deep > 0) & (out[..., 3] > 0)
    # each tone goes down the bark's own ramp, so the shade brings in no new colour
    ranks = np.digitize(out[at, :3] @ (0.3, 0.59, 0.11), (76, 102, 132, 165, 196))
    # and what is turned from the sun already grows no darker, so its furrows stay
    out[at, :3] = np.array(BARK, float)[np.where(ranks < 2, ranks, np.maximum(ranks - deep[at], 0))]
