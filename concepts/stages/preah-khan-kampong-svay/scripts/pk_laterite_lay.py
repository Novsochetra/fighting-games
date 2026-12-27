"""How the Laterite Road's stones are laid: true courses that follow its steps, long slabs among short ones, great blocks
at its foot, no joint over a joint. Knows only what is solid and where the courses lie.
"""
from dataclasses import dataclass, field

import numpy as np

# a course under this is no course: the stone over it goes down to the next line
LEAST = 8
# how wide stones are: (share, from, to); the great blocks of the lowest course apart
WIDTHS = ((0.42, 26, 46), (0.36, 17, 26), (0.22, 10, 16))
GREAT = ((0.7, 44, 70), (0.3, 30, 44))
APART = 4


@dataclass
class Stone:
    left: int
    top: int
    right: int
    bottom: int
    # which of its sides are open to the air
    airy: str = ''
    marks: list = field(default_factory=list)


def runs(flags):
    """The runs of True: (from, to)."""
    edges = np.flatnonzero(np.diff(np.concatenate([[0], np.asarray(flags).astype(int), [0]])))

    return list(zip(edges[::2].tolist(), edges[1::2].tolist()))


def courses_of(run, lines):
    """One column's solid run cut at the wall's own lines, no course thinner than a stone can be."""
    top, bottom = run
    cuts = [line for line in lines if top + LEAST <= line <= bottom - LEAST]

    return list(zip([top, *cuts], [*cuts, bottom]))


def bands(solid, left, right, lines):
    """Every course of a wall as (top, bottom, from, to): neighbours whose course runs through are one."""
    found = []
    going = {}
    for x in range(left, right + 1):
        here = {course for run in runs(solid[:, x]) for course in courses_of(run, lines)} if x < right else set()
        for course in [course for course in going if course not in here]:
            found.append((*course, going.pop(course), x))
        for course in here:
            going.setdefault(course, x)

    return sorted(found)


def widths_for(length, table, rng):
    """Stones that fill a length, drawn at random from a table of widths."""
    out = []
    while length > 0:
        kind = table[int(np.searchsorted(np.cumsum([row[0] for row in table]), rng.random(), side='right')) % len(table)]
        wide = int(rng.integers(kind[1], kind[2]))
        if length - wide < 10:
            wide = length if length <= kind[2] + 6 else length // 2
        out.append(wide)
        length -= wide

    return out


def misfit(joints, widths, above):
    """How badly a course sits on the one over it, and how alike its neighbours are."""
    over = sum(4 for joint in joints[:-1] if any(abs(joint - other) < APART for other in above))
    alike = sum(1 for one, other in zip(widths, widths[1:]) if abs(one - other) < 4)

    return over + alike


def laid(solid, wall, rng):
    """The stones of one wall: `wall` is (from, to, the rows its courses lie on)."""
    left, right, lines = wall
    stones, over = [], {}
    for top, bottom, start, end in bands(solid, left, right, lines):
        table = GREAT if bottom >= len(solid) and bottom - top >= 14 else WIDTHS
        above = [joint for row, joints in over.items() if row == top for joint in joints]
        tries = [widths_for(end - start, table, rng) for _ in range(60)]
        joined = [list(np.cumsum(widths) + start) for widths in tries]
        best = min(range(len(tries)), key=lambda i: misfit(joined[i], tries[i], above))
        x = start
        for wide in tries[best]:
            stones.append(Stone(x, top, x + wide, bottom))
            x += wide
        over.setdefault(bottom, []).extend(joined[best][:-1])

    return stones
