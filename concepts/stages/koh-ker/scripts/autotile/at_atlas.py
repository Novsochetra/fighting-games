"""The fixed atlas the game reads (the coder's layout, kk-autotile-handoff.md): 8 x 8 cells of 16,
a piece's variants side by side, and the same layout as JSON in the notes folder for tools and the
test maps (the game reads the layout from its own code, so no JSON ships with the game).
"""
import json

import numpy as np
from PIL import Image

from at_cells import CELL
from at_pieces import cycled

# row: the pieces of that row in column order, (name, how many cells)
LAYOUT = [
    [('lipL', 1), ('lip', 4), ('lipR', 1), ('lipOne', 1)],
    [('tl', 1), ('t', 4), ('tr', 1), ('colT', 1), ('single', 1)],
    [('l', 2), ('innerTL', 1), ('innerTR', 1), ('innerBL', 1), ('innerBR', 1), ('r', 2)],
    [('c', 8)],
    [('bl', 1), ('b', 4), ('br', 1), ('colB', 1), ('colM', 1)],
    [('capL', 1), ('capM', 4), ('capR', 1)],
    [('hang', 8)],
    [('back', 8)],
    # the odd stones of a stone kit (at_variety.py), laid among the plain fills now and then
    [('c2', 8)],
    # 8 px steps (at_edged.py): a free tread 8 px tall, and a column's course over an 8 px riser
    [('halfL', 1), ('halfM', 4), ('halfR', 1), ('halfOne', 1)],
    [('riserL', 2), ('riserR', 2)],
]


def cells_of(pieces, name, count):
    found = pieces.get(name)
    if found is None:
        return []

    return cycled(found if isinstance(found, list) else [found], count)


def atlas(pieces):
    out = np.zeros((len(LAYOUT) * CELL, 8 * CELL, 4), dtype=np.uint8)
    places = {}
    for row, line in enumerate(LAYOUT):
        column = 0
        for name, count in line:
            cells = cells_of(pieces, name, count)
            places[name] = [[column + i, row] for i in range(len(cells))]
            for i, cell in enumerate(cells):
                out[row * CELL:(row + 1) * CELL, (column + i) * CELL:(column + i + 1) * CELL] = cell
            column += count

    return out, places


def save(pieces, path, note, notes):
    image, places = atlas(pieces)
    Image.fromarray(image, 'RGBA').save(path, optimize=True)
    description = {'cell': CELL, 'note': note, 'pieces': {k: v for k, v in places.items() if v}}
    (notes / f'{path.stem}.json').write_text(json.dumps(description, indent=1) + '\n')

    return image, places
