"""Lays a kit's parts out as the engine's autotile atlas: 128 x 176, 16 px cells, eight to a row, the
insides of the edge cells clear so the wall's own field runs on under them."""
import numpy as np
from PIL import Image

CELL, HALF, WALK = 16, 8, 16
# a wall and a fringe are a screen wide, so nothing in them is on one screen twice
SCREEN = 384
LAYOUT = [
    ('lipL', 1), ('lip', 4), ('lipR', 1), ('lipOne', 1), None,
    ('tl', 1), ('t', 4), ('tr', 1), ('colT', 1), ('single', 1), None,
    ('l', 2), ('innerTL', 1), ('innerTR', 1), ('innerBL', 1), ('innerBR', 1), ('r', 2), None,
    ('c', 8), None,
    ('bl', 1), ('b', 4), ('br', 1), ('colB', 1), ('colM', 1), None,
    ('capL', 1), ('capM', 4), ('capR', 1), None,
    None, None, None,
    ('halfL', 1), ('halfM', 4), ('halfR', 1), ('halfOne', 1), None,
    ('riserL', 2), ('riserR', 2),
]


def clear(rows=CELL, columns=CELL):
    return np.zeros((rows, columns, 4), np.uint8)


def lay(under, over):
    """`over` on `under`: solid pixels cover, soft ones darken what is solid and add up on the clear."""
    cover, base = over[..., 3:4] / 255.0, under[..., 3:4] / 255.0
    alpha = cover + base * (1 - cover)
    rgb = np.where(alpha > 0, (over[..., :3] * cover + under[..., :3] * base * (1 - cover)) / np.maximum(alpha, 1e-6), 0)

    return np.dstack([rgb, alpha * 255]).round().astype(np.uint8)


def stacked(*layers):
    out = layers[0]
    for layer in layers[1:]:
        out = lay(out, layer)

    return out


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


def split(strip):
    return [strip[:, x:x + CELL] for x in range(0, strip.shape[1], CELL)]


def quarter(cell, corner):
    out = clear()
    rows = slice(0, HALF) if corner[0] == 'T' else slice(HALF, CELL)
    columns = slice(0, HALF) if corner[1] == 'L' else slice(HALF, CELL)
    out[rows, columns] = cell[rows, columns]

    return out


def lips(tops):
    names = {'lipL': 'left', 'lipR': 'right', 'lipOne': 'one'}
    cells = {name: [tops[key][:WALK]] for name, key in names.items()}

    return {**cells, 'lip': split(tops['run'][:WALK])}


def corners(parts):
    """The four outside corners: a side's own corner stones, the top or the foot over them."""
    tops, sides, feet, steps = parts['tops'], parts['corners'], parts['feet'], parts['round']
    made = {}
    for hand, key in (('l', 'left'), ('r', 'right')):
        made[f't{hand}'] = [lay(rounded(sides[hand], f't{hand}', steps['top']), tops[key][WALK:])]
        made[f'b{hand}'] = [rounded(lay(feet[key], sides[f'b{hand}']), f'b{hand}', steps['foot'])]

    return made


def treads(parts):
    """Free half blocks: all of it in the upper 8 rows, a thin top over a thin foot."""
    out = {}
    for name, key in (('halfL', 'left'), ('halfR', 'right'), ('halfOne', 'one')):
        out[name] = [parts['treads'][key]]

    out['halfM'] = split(parts['treads']['run'])

    return out


def cells_of(parts):
    one = corners(parts)
    run = split(parts['tops']['run'][WALK:])
    feet = split(parts['feet']['run'])
    left, right = parts['sides']['l'], parts['sides']['r']
    lone = lay(beside(rounded(parts['corners']['l'], 'tl', parts['round']['top']),
                      rounded(parts['corners']['r'], 'tr', parts['round']['top'])), parts['tops']['one'][WALK:])
    base = parts.get('stump', beside(one['bl'][0], one['br'][0]))
    lone = parts.get('head', lone)

    return {
        **lips(parts['tops']), **one, 't': run, 'b': feet, 'colT': [lone], 'colB': [base],
        'single': [over(lone, base)],
        'l': [left[:CELL], left[CELL:]], 'r': [right[:CELL], right[CELL:]],
        'colM': [parts['post']],
        **{f'inner{at}': [quarter(cell, at)] for at, cell in parts['inner'].items()},
        'capL': [over(one['tl'][0], one['bl'][0])], 'capR': [over(one['tr'][0], one['br'][0])],
        'capM': [over(top, low) for top, low in zip(run, feet)],
        **treads(parts),
        'riserL': risers(parts, one, run[:2], 'l'), 'riserR': risers(parts, one, run[2:], 'r'),
        'c': split(parts['fill'][:CELL, :CELL * 8]),
    }


def risers(parts, corners_made, runs, hand):
    """The first course beside a drop of half a block, one a step in turn: a corner for its upper half, the kit's
    second one (`steps`) at every other step if it has it; and under that the inner corner, where the lower
    ground's own top runs into the wall (`under_steps`, if that is another than at the foot of a wall)."""
    own, other = corners_made[f't{hand}'][0], parts.get('steps', {}).get(hand)
    ends = [own, own if other is None else lay(parts['corners'][hand], other)]
    inner = parts.get('under_steps', parts['inner'])[f'T{hand.upper()}']

    return [over(end, lay(top, np.concatenate([clear(HALF), inner[:HALF]]))) for end, top in zip(ends, runs)]


def atlas(parts):
    cells = cells_of(parts)
    out = np.zeros((176, 128, 4), np.uint8)
    row = column = 0
    for entry in LAYOUT:
        if entry is None:
            row, column = row + 1, 0
            continue

        name, count = entry
        for i in range(count):
            out[row * CELL:(row + 1) * CELL, column * CELL:(column + 1) * CELL] = cells[name][i % len(cells[name])]
            column += 1

    return Image.fromarray(out)
