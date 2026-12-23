"""The red check krama one of them left behind over the edge of a lintel."""
import numpy as np
from PIL import Image

from bm_inks import KRAMA, OUTLINE, in_light
from bm_kit_matter import ramp

CLOTH = in_light(KRAMA, 'heap')
PALE = ramp('#7d8f86', '#b9c3a8', '#dfe2c4')
# rows of ink: o the line, 1 to 4 red from dark to light, a to c pale from shade to light
HUNG = (
    '.oooooooo.',
    'o34b4c4b3o',
    'o3bcb4cb4o',
    'o24b3b4b3o',
    'o2ab4b3a2o',
    'o13b3a3b1o',
    'o2a2b3b2o.',
    'o13a3b2a1o',
    'o1a2a3a2.o',
    '.o2a2b2ao.',
    '.o1a1a2o..',
    '..o1a1ao..',
    '..o2oo1o..',
    '...o..o...',
)
INKS = {'o': np.array(OUTLINE['heap']), **{str(i): CLOTH[i] for i in range(1, 5)}, **dict(zip('abc', PALE))}


def drawn(rows):
    out = np.zeros((len(rows), len(rows[0]), 4), np.uint8)
    for y, row in enumerate(rows):
        for x, key in enumerate(row):
            if key in INKS:
                out[y, x] = (*INKS[key].astype(int), 255)

    return Image.fromarray(out)


def hung():
    return drawn(HUNG)
