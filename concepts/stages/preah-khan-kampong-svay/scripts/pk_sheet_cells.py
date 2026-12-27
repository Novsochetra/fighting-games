"""Lays a kit's parts out as the pictures the strip drawer reads: the atlas (`kit-`, 128 x 176, 16 px cells, the
insides clear so the wall runs on under them) and the long runs (`mat-`: rows of blades, tops, undersides, whole
ledges and treads, then eight cells of left side and eight of right).

`parts`: `fill`; the runs `top` and `ledge` (32 rows, walk line on row 16), `foot` (16) and `tread` (8); `sides`
(128 rows a hand) and `ends`, `risers` (cells of blades over cells of corner, a hand; two risers each).
"""
import numpy as np

from pk_sheet import clear, light, solid
from pk_sheet_runs import CELL, LIP, over
from pk_sheet_stones import INK

HALF = CELL // 2


def split(strip):
    return [strip[:, x:x + CELL] for x in range(0, strip.shape[1], CELL)]


def beside(left, right):
    return np.concatenate([left[:, :HALF], right[:, HALF:]], axis=1)


def stacked(upper, lower):
    return np.concatenate([upper[:HALF], lower[HALF:]])


def fillet(where, steps=(5, 3, 2, 1, 1)):
    """Where a ceiling turns down into a wall: a little dusk in the corner's own quarter."""
    out = clear(CELL, CELL)
    for i, count in enumerate(steps):
        columns = slice(0, count) if where == 'L' else slice(CELL - count, CELL)
        out[CELL - 1 - i, columns] = [*INK, 255]

    return out


def run_in(mat, hand, reach=(6, 5, 5, 3, 2, 1)):
    """Where lower ground meets a wall: a joint down the wall's edge, so no stone is cut, and the ground's grass a
    little way on over the wall's foot."""
    out = clear(CELL, CELL)
    out[:HALF, 0 if hand == 'L' else CELL - 1] = [*INK, 255]
    for y, count in enumerate(reach):
        columns = slice(0, count) if hand == 'L' else slice(CELL - count, CELL)
        out[y, columns] = mat[LIP + y, columns]

    return out


def riser(corner, inner):
    """Beside a drop of half a block: the whole corner stone, the lower ground's grass over its foot."""
    return over(corner, np.concatenate([clear(HALF, CELL), inner[:HALF]]))


def nooks(parts):
    """Where a ceiling turns down into a wall: the kit's own (`nooks`, a cell a hand), or a little dusk."""
    own = parts.get('nooks')

    return [own[hand] for hand in 'lr'] if own else [fillet('L'), fillet('R')]


def corners(parts):
    tl, tr = (parts['ends'][hand][LIP:] for hand in 'lr')
    bl, br = (parts['feet'][hand] for hand in 'lr')

    return tl, tr, bl, br


def ledge_ends(parts):
    """The ends of a ledge one course tall: the kit's own (`ledge_ends`, cells as `ends`), or its corners over its feet."""
    tl, tr, bl, br = corners(parts)
    own = parts.get('ledge_ends')

    return [own[hand][LIP:] for hand in 'lr'] if own else [stacked(tl, bl), stacked(tr, br)]


def tread_ends(parts):
    left, right = (parts['tread_ends'][hand] for hand in 'lr')

    return left, right, beside(left, right)


def padded(cell):
    return np.concatenate([cell, clear(CELL - len(cell), cell.shape[1])])


def atlas(parts):
    top, sides, ends = parts['top'], parts['sides'], parts['ends']
    tops, feet = split(top[LIP:])[:4], split(parts['foot'])[:4]
    tl, tr, bl, br = corners(parts)
    inner = {hand: run_in(parts['mat'], hand) for hand in 'LR'}
    left, right, lone = tread_ends(parts)
    cap_left, cap_right = ledge_ends(parts)
    rows = [
        [ends['l'][:LIP], *split(top[:LIP])[:4], ends['r'][:LIP], beside(ends['l'], ends['r'])[:LIP]],
        [tl, *tops, tr, parts['lone'][LIP:], parts['lone'][LIP:]],
        [*split_down(sides['l'])[:2], inner['L'], inner['R'], *nooks(parts), *split_down(sides['r'])[:2]],
        split(parts['fill'][HALF:HALF + CELL, :8 * CELL]),
        [bl, *feet, br, beside(bl, br), beside(split_down(sides['l'])[0], split_down(sides['r'])[0])],
        [cap_left, *split(parts['ledge'][LIP:])[:4], cap_right],
        *[[], [], []],
        [padded(left), *[padded(cell) for cell in split(parts['tread'])[:4]], padded(right), padded(lone)],
        [riser(end[LIP:], inner[hand.upper()]) for hand in 'lr' for end in parts['risers'][hand]],
    ]

    return grid(rows, 8)


def split_down(side):
    return [side[y:y + CELL] for y in range(0, len(side), CELL)]


def grid(rows, columns):
    out = clear(len(rows) * CELL, columns * CELL)
    for row, cells in enumerate(rows):
        for column, cell in enumerate(cells):
            out[row * CELL:(row + 1) * CELL, column * CELL:(column + 1) * CELL] = cell

    return out


def mat(parts):
    top = parts['top']
    rows = [split(top[:LIP]), split(top[LIP:]), split(parts['foot']), split(parts['ledge'][LIP:]), split(padded(parts['tread']))]

    return grid([*rows, [cell for hand in 'lr' for cell in split_down(parts['sides'][hand])]], len(rows[0]))


def jump(picture, one, other):
    both = solid(picture)[:, one] & solid(picture)[:, other]
    tone = light(picture)

    return np.abs(tone[both, one] - tone[both, other]).mean() if both.any() else 0


def has_seam(picture):
    """Whether a picture that goes round jumps more at its own ends than at its loudest joint inside."""
    width = picture.shape[1]

    return jump(picture, width - 1, 0) > max(jump(picture, x, x + 1) for x in range(width - 1))


def problems(pictures):
    """What the game's tests would refuse, by name of the picture."""
    found = []
    for name, picture in pictures.items():
        if not set(np.unique(picture[..., 3])) <= {0.0, 255.0}:
            found.append(f'{name}: soft pixels')
        red, green, blue = (picture[..., i] for i in range(3))
        if (solid(picture) & (red - green > 80) & (blue - green > 40)).any():
            found.append(f'{name}: pink')
        if picture.shape[1] % CELL:
            found.append(f'{name}: {picture.shape[1]} wide')
    found += [f'{name}: a seam where it wraps' for name in ('fill', 'mat', 'fringe') if has_seam(pictures[name])]
    if has_seam(pictures['fill'].transpose(1, 0, 2)):
        found.append('fill: a seam under its last row')
    if (~solid(pictures['fill'])).any():
        found.append('fill: holes')
    if not solid(pictures['mat'])[CELL].all() or not solid(pictures['kit'])[CELL, :6 * CELL].all():
        found.append('the walk line is open')
    if not solid(pictures['fringe'])[-1].any():
        found.append('fringe: nothing on its last row')

    return found
