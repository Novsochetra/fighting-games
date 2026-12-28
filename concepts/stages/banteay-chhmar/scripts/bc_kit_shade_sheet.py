"""Lays a shaded kit's drawings out as the engine asks: `kit-<name>.png`, the autotile atlas (128 x 176,
16 px cells, the insides of edge cells clear so the wall runs on under them), and `mat-<name>.png`, its
long runs with eight cells of each side. (After Neak Pean's `np_kit_shade_atlas.py`.)

A kit brings `tops`, `ledges`, `treads` and `feet`, each by the names run, left, right, one (a top is 32 rows: 16
over the walk line and 16 under it, the others 16), `sides`, `ends`, `inner` and `fill`.
"""
import numpy as np

from bc_kit_shade_matter import lay

CELL, HALF = 16, 8
NAMES = dict(left='L', right='R', one='One')
ROWS = [
    (('lipL', 1), ('lip', 4), ('lipR', 1), ('lipOne', 1)),
    (('tl', 1), ('t', 4), ('tr', 1), ('colT', 1), ('single', 1)),
    (('l', 2), ('innerTL', 1), ('innerTR', 1), ('innerBL', 1), ('innerBR', 1), ('r', 2)),
    (('c', 8),),
    (('bl', 1), ('b', 4), ('br', 1), ('colB', 1), ('colM', 1)),
    (('capL', 1), ('capM', 4), ('capR', 1)),
    (), (), (),
    (('halfL', 1), ('halfM', 4), ('halfR', 1), ('halfOne', 1)),
    (('riserL', 2), ('riserR', 2)),
]


def clear(rows=CELL, columns=CELL):
    return np.zeros((rows, columns, 4), np.uint8)


def beside(left, right):
    return np.concatenate([left[:, :HALF], right[:, HALF:]], 1)


def over(upper, lower):
    return np.concatenate([upper[:HALF], lower[HALF:]])


def split(strip):
    return [strip[:, x:x + CELL] for x in range(0, strip.shape[1], CELL)]


def split_down(strip):
    return [strip[y:y + CELL] for y in range(0, len(strip), CELL)]


def quarter(cell, corner):
    out = clear()
    rows = slice(0, HALF) if corner[0] == 'T' else slice(HALF, CELL)
    columns = slice(0, HALF) if corner[1] == 'L' else slice(HALF, CELL)
    out[rows, columns] = cell[rows, columns]

    return out


def corners(kit):
    """The four outside corners: a side's own stones under the top's end, or over the foot's."""
    out = {}
    for hand, key in (('l', 'left'), ('r', 'right')):
        out[f't{hand}'] = lay(kit['ends'][f't{hand}'], kit['tops'][key][CELL:])
        out[f'b{hand}'] = kit['feet'][key]

    return out


def riser(corner, top, inner):
    """The first course beside a drop of half a block: a corner for its upper half, and under that the
    lower ground's own top running into the wall."""
    return over(corner, lay(top, np.concatenate([clear(HALF), inner[:HALF]])))


def cells_of(kit):
    made, tops, inner = corners(kit), kit['tops'], {at: quarter(cell, at) for at, cell in kit['inner'].items()}
    run, sides = split(tops['run'][CELL:]), kit['sides']
    lone = lay(beside(kit['ends']['tl'], kit['ends']['tr']), tops['one'][CELL:])

    return {
        'lip': split(tops['run'][:CELL])[:4], 't': run[:4], 'b': split(kit['feet']['run'])[:4],
        **{f'lip{name}': [tops[key][:CELL]] for key, name in NAMES.items()},
        **{name: [cell] for name, cell in made.items()},
        **{f'inner{at}': [cell] for at, cell in inner.items()},
        **{name: [sides[name][:CELL], sides[name][CELL:CELL * 2]] for name in 'lr'},
        'colT': [lone], 'colB': [kit['feet']['one']], 'colM': [beside(sides['l'][:CELL], sides['r'][:CELL])],
        'single': [kit['ledges']['one']], 'capL': [kit['ledges']['left']], 'capR': [kit['ledges']['right']],
        'capM': split(kit['ledges']['run'])[:4], 'halfM': split(kit['treads']['run'])[:4],
        **{f'half{name}': [kit['treads'][key]] for key, name in NAMES.items()},
        'riserL': [riser(made['tl'], cell, inner['TL']) for cell in run[4:6]],
        'riserR': [riser(made['tr'], cell, inner['TR']) for cell in run[6:8]],
        'c': split(kit['fill'][:CELL, :CELL * 8]),
    }


def atlas(kit):
    cells, out = cells_of(kit), clear(CELL * len(ROWS), CELL * 8)
    for row, entries in enumerate(ROWS):
        pieces = [cells[name][i % len(cells[name])] for name, count in entries for i in range(count)]
        for column, cell in enumerate(pieces):
            out[row * CELL:(row + 1) * CELL, column * CELL:(column + 1) * CELL] = cell

    return out


def mat(kit):
    run = kit['tops']['run']
    sides = np.concatenate([*split_down(kit['sides']['l']), *split_down(kit['sides']['r'])], 1)
    sides = np.concatenate([sides, clear(CELL, run.shape[1] - sides.shape[1])], 1)

    return np.concatenate([run[:CELL], run[CELL:], kit['feet']['run'], kit['ledges']['run'], kit['treads']['run'], sides])
