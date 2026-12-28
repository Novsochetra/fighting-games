"""Lays a kit's parts out as the two pictures the game reads: the atlas (`kit-`, 128 x 176, 16 px cells)
and the long runs (`mat-`: rows of lips, tops, undersides, ledges and treads, then eight cells of left
side and eight of right). `tops` are 32 rows tall, the walk line on row 16; all insides are clear."""
import numpy as np

from bc_kit_tones import lay

CELL, HALF, WALK = 16, 8, 16


def clear(rows=CELL, columns=CELL):
    return np.zeros((rows, columns, 4), np.uint8)


def split(strip):
    return [strip[:, x:x + CELL] for x in range(0, strip.shape[1], CELL)]


def beside(left, right):
    return np.concatenate([left[:, :HALF], right[:, HALF:]], 1)


def over(upper, lower):
    return np.concatenate([upper[:HALF], lower[HALF:]])


def rounded(cell, corner, steps):
    """Clears what a round corner leaves out: `steps` pixels from the corner's own row on."""
    out = cell.copy()
    for i, count in enumerate(steps):
        row = i if corner[0] == 't' else CELL - 1 - i
        columns = slice(0, count) if corner[1] == 'l' else slice(CELL - count, CELL)
        out[row, columns] = 0

    return out


def corner_cells(parts):
    """The four outside corners: a side's own stones, the top or the foot over them."""
    made = {}
    for hand in 'lr':
        side = rounded(parts['corners'][f't{hand}'], f't{hand}', parts['round'][0])
        made[f't{hand}'] = lay(side, parts['tops'][hand][WALK:])
        foot = parts['feet'][:, :CELL].copy()
        near = np.arange(CELL) if hand == 'l' else CELL - 1 - np.arange(CELL)
        foot[:, near < 6] = 0
        made[f'b{hand}'] = rounded(lay(foot, parts['corners'][f'b{hand}']), f'b{hand}', parts['round'][1])

    return made


def run_in(top, hand):
    """Lower ground beside a wall: its top goes on a few pixels against the wall's foot and is lost."""
    out = clear()
    near = np.arange(HALF) if hand == 'L' else HALF - 1 - np.arange(HALF)
    shown = near[None] < 6 - np.arange(HALF)[:, None] * 0.7
    part = top[WALK:WALK + HALF, :HALF] if hand == 'L' else top[WALK:WALK + HALF, -HALF:]
    out[:HALF, slice(0, HALF) if hand == 'L' else slice(HALF, CELL)] = np.where(shown[..., None], part, 0)

    return out


def nook(hand, colour, under=None):
    """Where an underside runs into a wall: a little dark in the corner's own quarter. A deep moulding
    is crisp and takes none."""
    out = clear()
    y, x = np.mgrid[0:CELL, 0:CELL]
    far = np.hypot(x if hand == 'L' else CELL - 1 - x, CELL - 1 - y)
    out[..., :3] = colour
    out[..., 3] = np.select([far < 2.5, far < 4.5, far < 6.5], [130, 80, 36], 0)
    # under a top one block tall a deep moulding runs on over the pier, so its lower half stands here
    if under is None:
        return out

    moulding = clear()
    half = slice(0, HALF) if hand == 'L' else slice(HALF, CELL)
    moulding[HALF:, half] = under[HALF:, half]

    return moulding


def ledge(top, foot, tall):
    """A whole ledge `tall` rows high: the top over the last rows of the underside."""
    return lay(foot[CELL - tall:], top[WALK:WALK + tall])


def low(cell):
    return np.concatenate([cell, clear(HALF, cell.shape[1])])


def tread(top, foot, ends=''):
    out = ledge(top, foot, HALF).copy()
    # a soft shade over nothing would hang in the air
    out[out[..., 3] < 255] = 0
    for row, count in ((HALF - 1, 3), (HALF - 2, 1)):
        if 'l' in ends:
            out[row, :count] = 0
        if 'r' in ends:
            out[row, out.shape[1] - count:] = 0

    return low(out)


def riser(corner, top, inner):
    """The first course beside a drop of half a block: the corner over the lower top running in."""
    return over(corner, lay(top, np.concatenate([clear(HALF), inner[:HALF]])))


def grid(rows, columns):
    out = np.zeros((len(rows) * CELL, columns * CELL, 4), np.uint8)
    for row, cells in enumerate(rows):
        for column, cell in enumerate(cells):
            out[row * CELL:(row + 1) * CELL, column * CELL:(column + 1) * CELL] = cell

    return out


def atlas(parts):
    tops, foot, sides = parts['tops'], parts['feet'], parts['sides']
    lips, runs, feet = (split(strip)[:4] for strip in (tops['run'][:WALK], tops['run'][WALK:], foot))
    made = corner_cells(parts)
    tl, tr, bl, br = (made[name] for name in ('tl', 'tr', 'bl', 'br'))
    lone, base = lay(beside(tl, tr), tops['one'][WALK:]), beside(bl, br)
    under = runs[0] if parts.get('deep_top') else None
    inner = {'TL': run_in(tops['run'], 'L'), 'TR': run_in(tops['run'], 'R'), 'BL': nook('L', parts['shade'], under), 'BR': nook('R', parts['shade'], under)}
    rows = [
        [tops['l'][:WALK], *lips, tops['r'][:WALK], tops['one'][:WALK]],
        [tl, *runs, tr, lone, lay(over(lone, base), tops['one'][WALK:])],
        [*split_down(sides['l'])[:2], *inner.values(), *split_down(sides['r'])[:2]],
        split(parts['fill'][:CELL, :CELL * 8]),
        [bl, *feet, br, base, beside(sides['l'][:CELL], sides['r'][:CELL])],
        [lay(over(tl, bl), tops['l'][WALK:]), *[ledge(top, under, CELL) for top, under in ((tops['run'][:, x:x + CELL], foot[:, x:x + CELL]) for x in range(0, 64, CELL))], lay(over(tr, br), tops['r'][WALK:])],
        [], [], [],
        [tread(tops['l'], bl, 'l'), *split(tread(tops['run'][:, :64], foot[:, :64])), tread(tops['r'], br, 'r'), tread(tops['one'], base, 'lr')],
        [riser(tl, runs[0], inner['TL']), riser(tl, runs[1], inner['TL']), riser(tr, runs[2], inner['TR']), riser(tr, runs[3], inner['TR'])],
    ]

    return grid(rows, 8)


def split_down(strip):
    return [strip[y:y + CELL] for y in range(0, len(strip), CELL)]


def mat(parts):
    run, foot = parts['tops']['run'], parts['feet']
    rows = [run[:WALK], run[WALK:], foot, ledge(run, foot, CELL), tread(run, foot)]
    side = [cell for hand in 'lr' for cell in split_down(parts['sides'][hand])]

    return grid([*map(split, rows), side], run.shape[1] // CELL)
