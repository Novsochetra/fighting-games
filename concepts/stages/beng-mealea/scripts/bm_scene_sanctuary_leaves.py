"""Small things of the court: single leaves on its stones, each lying as it fell, and the petals somebody let
drop on the way from the altar to the gate."""
import numpy as np
from PIL import Image

from bm_inks import MARIGOLD, OUTLINE, RUST_CLOTH, in_light

DRY, GOLD = in_light(RUST_CLOTH, 'heap'), in_light(MARIGOLD, 'heap')
# o the line under it, 1 to 4 from its shade to its light
SHAPES = {
    'leaf-0': ('..34.', '1243.', '.ooo.'),
    'leaf-1': ('.4..', '342.', '.231', '..oo'),
    'leaf-2': ('343.21', '.ooo.o'),
}
PETALS = {'petal-0': ('34.', 'oo.'), 'petal-1': ('.4.3', '3o.o', 'o...')}


def drawn(rows, colours):
    out = np.zeros((len(rows), len(rows[0]), 4), np.uint8)
    for y, row in enumerate(rows):
        for x, key in enumerate(row):
            if key != '.':
                out[y, x] = (*(np.array(OUTLINE['heap']) if key == 'o' else colours[int(key)]).astype(int), 255)

    return Image.fromarray(out)


LEAVES = {
    **{f'dress/heap-{name}': (lambda rows=rows: drawn(rows, DRY)) for name, rows in SHAPES.items()},
    **{f'dress/heap-{name}': (lambda rows=rows: drawn(rows, GOLD)) for name, rows in PETALS.items()},
}
