"""Lays a kit's parts out as the two pictures the game reads: the atlas (128 x 176, 16 px cells, its insides
clear so the wall runs on under them) and the long runs (`top-`: rows of lips, tops, undersides, whole ledges,
treads, then eight cells of left side and eight of right).
"""
import numpy as np

from sp_kits_edges import CELL, OUTLINE, clear, mirrored, over, rounded
from sp_kits_runs import LIP, ledges, squeezed

HALF = CELL // 2
SIDE_CELLS = 8


def split(strip):
    return [strip[:, x:x + CELL] for x in range(0, strip.shape[1], CELL)]


def beside(left, right):
    return np.concatenate([left[:, :HALF], right[:, HALF:]], axis=1)


def stacked(upper, lower):
    return np.concatenate([upper[:HALF], lower[HALF:]])


def corner(kind, parts):
    hand = kind[1]
    side = parts['sides'][hand][:CELL]
    if kind[0] == 't':
        return over(side, parts['ends'][hand][LIP:])

    foot = parts['foot'][:, :CELL]
    shaped = side.copy()
    across = np.arange(CELL)[None] if hand == 'l' else CELL - 1 - np.arange(CELL)[None]
    # the foot's stones run in from past the side's own
    inside = (across >= 5) & (foot[..., 3] > 0)
    shaped = np.where(inside[..., None], over(shaped, foot), shaped)
    lowest = np.where(foot[:, 8:9, 3] > 0)[0].max()
    shaped[lowest + 1:] = 0
    shaped[lowest, shaped[lowest, :, 3] > 0] = [*OUTLINE, 255]

    return rounded_foot(shaped, hand, lowest)


def rounded_foot(cell, hand, lowest):
    solid = np.flatnonzero(cell[lowest - 4, :, 3])
    edge = solid.min() if hand == 'l' else CELL - 1 - solid.max()
    out = cell.copy()
    out[:lowest + 1] = rounded(cell[:lowest + 1], f'b{hand}', [edge + step for step in (4, 2, 1)])

    return out


def fillet(where, steps=(5, 3, 2, 1, 1)):
    """Where a ceiling turns down into a wall: a little dark stone in the corner's own quarter."""
    out = clear()
    for i, count in enumerate(steps):
        y = i if where[0] == 'T' else CELL - 1 - i
        columns = slice(0, count) if where[1] == 'L' else slice(CELL - count, CELL)
        out[y, columns] = [*OUTLINE, 255]

    return out


def run_in(end, hand):
    """Where lower ground runs into a wall: its top goes on under the wall's foot and is lost there."""
    out = clear()
    top = end[LIP:LIP + HALF, :HALF] if hand == 'L' else end[LIP:LIP + HALF, -HALF:]
    across = np.arange(HALF)[None] if hand == 'L' else HALF - 1 - np.arange(HALF)[None]
    reach = 6 - np.arange(HALF)[:, None] // 2

    shown = np.where((across < reach)[..., None], top, 0)
    shown[(across == reach) & (top[..., 3] > 0)] = [*OUTLINE, 255]
    out[:HALF, :HALF] = shown if hand == 'L' else 0
    if hand == 'R':
        out[:HALF, HALF:] = shown

    return out


def riser(top_corner, top, inner):
    # beside a drop of half a block: the corner over the lower ground's own top running in
    low = over(top, np.concatenate([clear(HALF), inner[:HALF]]))

    return stacked(top_corner, low)


def atlas(parts):
    run, foot, sides, ends = parts['run'], parts['foot'], parts['sides'], parts['ends']
    tops, feet = split(run[LIP:])[:4], split(foot)[:4]
    tl, tr, bl, br = (corner(kind, parts) for kind in ('tl', 'tr', 'bl', 'br'))
    lone, base = beside(tl, tr), beside(bl, br)

    inner = {'TL': run_in(run, 'L'), 'TR': run_in(run, 'R'), 'BL': fillet('BL'), 'BR': fillet('BR')}
    low = {name: squeezed(stacked(top, under), HALF) for name, top, under in (('L', tl, bl), ('R', tr, br), ('One', lone, base))}
    pad = lambda cell: np.concatenate([cell, clear(CELL - len(cell))])
    rows = [
        [ends['l'][:LIP], *split(run[:LIP])[:4], ends['r'][:LIP], beside(ends['l'][:LIP], ends['r'][:LIP])],
        [tl, *tops, tr, lone, stacked(lone, base)],
        [sides['l'][:CELL], sides['l'][CELL:2 * CELL], *inner.values(), sides['r'][:CELL], sides['r'][CELL:2 * CELL]],
        split(np.dstack([parts['fill'][:CELL, :8 * CELL], np.full((CELL, 8 * CELL), 255)])),
        [bl, *feet, br, base, beside(sides['l'][:CELL], sides['r'][:CELL])],
        [stacked(tl, bl), *split(parts['ledge'])[:4], stacked(tr, br)],
        [], [], [],
        [pad(low['L']), *[pad(cell) for cell in split(parts['tread'])[:4]], pad(low['R']), pad(low['One'])],
        [riser(tl, tops[0], inner['TL']), riser(tl, tops[1], inner['TL']), riser(tr, tops[2], inner['TR']), riser(tr, tops[3], inner['TR'])],
    ]

    return grid(rows, 8)


def grid(rows, columns):
    out = np.zeros((len(rows) * CELL, columns * CELL, 4))
    for row, cells in enumerate(rows):
        for column, cell in enumerate(cells):
            out[row * CELL:(row + 1) * CELL, column * CELL:(column + 1) * CELL] = cell

    return out


def mat(parts):
    run, foot, sides = parts['run'], parts['foot'], parts['sides']
    tread = np.concatenate([parts['tread'], clear(HALF, run.shape[1])])
    rows = [split(run[:LIP]), split(run[LIP:]), split(foot), split(parts['ledge']), split(tread)]
    side = [sides[hand][i * CELL:(i + 1) * CELL] for hand in 'lr' for i in range(SIDE_CELLS)]

    # a short run goes round again, so the sixteen sides have room under it
    again = -(-2 * SIDE_CELLS // len(rows[0]))

    return grid([*[cells * again for cells in rows], side], len(rows[0]) * again)


def ledge_parts(run, foot):
    return {'ledge': ledges(run[LIP:], foot, CELL), 'tread': ledges(run[LIP:], foot, HALF)}


__all__ = ['atlas', 'mat', 'ledge_parts', 'mirrored']
