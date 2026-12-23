"""The passages' ground under its slabs, which is all that is seen of it over the foot of the screen: low courses by turns
with less low ones, no block of it a great blank square, a length of carved cornice here and there that was built in, a
tone darker than the wall behind it, so that nothing but what one walks on is pale."""
import numpy as np

from bm_kit_pass_bond import OPEN
from bm_kit_pass_roots import strand

# from this row down it is ground
FIRST = 150
# a block at least so (wide, tall) is cut into two courses, and one so wide in two lengths
LOW, LONG = (12, 17), 36
# what is left of a stone behind another is of no colour of its own
SLIVER = 9
# how much of a stone at a wall's open end stays whole, so its arris has no joint the atlas's own does not have
ARRIS = 7
# how a tall one is divided, turn by turn, and a long one
DOWN, ACROSS = (0.4, 0.62, 0.47, 0.56), (0.36, 0.67, 0.58, 0.3)
WEAR = (0.2, 0.14, 0.28, 0.2, 0.13, 0.05)
# its darkest face is still a stone, and no hole
FACE = dict(base=2.45, own=0.55, damp=0.4, patch=1.1, light=2.1, low=0.8, joint=0.5, tight=0.25, kinds=WEAR, fine=True, least=1.6)
SPECS = dict(
    course=FACE, sliver=dict(FACE, base=2.1, own=0.2), quoin=dict(FACE, base=3.05, own=0.4, damp=0.1), riser=dict(FACE, base=2.85, own=0.5, damp=0.1), lintel=dict(FACE, base=2.4, own=0.3),
)


def is_ground(rows, share=0.6):
    return len(rows) > 0 and (rows >= FIRST).mean() > share


def open_ends(road, box):
    """Which ends of a block of the ground are a wall's end, with air beside them."""
    left, top, wide, tall = box
    row = (top + tall // 2) // 8

    return not road.is_solid(row, (left - 3) // 16), not road.is_solid(row, (left + wide + 2) // 16)


def cut(labels, name, where):
    """The part of a stone `where` is true for is a stone of its own."""
    fresh = int(labels.max()) + 1
    labels[(labels == name) & where] = fresh

    return fresh


def coursed(road, stones, random):
    """Every tall block of the ground is two courses, every long one two stones, no joint over the next one's."""
    labels, turn = stones.labels, 0
    y, x = np.indices(labels.shape)
    # a stair's risers lie in courses already (bm_kit_pass_steps.py)
    kept = {name for name, _ in stones.of('cap', 'riser')}
    for name in [each for each in np.unique(labels[FIRST:]) if each != OPEN and each not in kept]:
        rows, columns = np.nonzero(labels == name)
        if not is_ground(rows) or columns.max() - columns.min() > 200:
            continue

        kind = stones.kinds.setdefault(name, 'course')
        left, top, wide, tall = columns.min(), rows.min(), np.ptp(columns) + 1, np.ptp(rows) + 1
        if wide < SLIVER:
            stones.kinds[name] = 'sliver'
            continue

        ends = open_ends(road, (left, top, wide, tall)) if kind == 'quoin' else (False, False)
        first, last = left + ARRIS * ends[0], left + wide - ARRIS * ends[1]
        if last - first < LOW[0]:
            continue

        upper, lower = name, None
        if tall >= LOW[1]:
            row = top + round(tall * DOWN[turn % 4]) + int(random.integers(-1, 2))
            lower = cut(labels, name, (y >= row) & (x >= first) & (x < last))
            stones.kinds[lower] = kind

        if last - first >= LONG:
            # one of the two stays whole: a long stone bears on two short ones, or lies on them
            column = first + round((last - first) * ACROSS[turn % 4])
            stones.kinds[cut(labels, lower if lower and turn % 3 else upper, x >= column)] = kind

        turn += 1


def soft_joints(tones, labels, stones):
    """The line between two stones is dark; the gap under a slab is darker."""
    height = len(labels)
    under = np.zeros(labels.shape, bool)
    for _, (left, top, wide, tall) in stones.of('cap'):
        under[top:top + tall + 3, np.arange(left, left + wide) % labels.shape[1]] = True

    rows = np.arange(height)[:, None] >= FIRST

    return np.where((labels == OPEN) & rows & ~under, np.maximum(tones, FACE['joint']), tones)


def tufts(size, places, seed):
    """Threads of root that found the joint under a slab and hang over the stones below it, as tones: `places` are (x, the
    row, how long the longest is, how many)."""
    random = np.random.default_rng(seed)
    out = np.full(size[::-1], np.nan)
    for x, row, long, many in places:
        for i in range(many):
            share = (1, 0.55, 0.8, 0.4, 0.65)[i % 5]
            strand(out, (x + (0, 4, -3, 7, -6)[i % 5], row), round(long * share), 2 if i in (0, 2) else 1, random)

    return out + 0.8
