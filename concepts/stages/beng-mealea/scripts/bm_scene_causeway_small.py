"""The small animals by the road at their own size, drawn pixel by pixel: a kingfisher no taller than a hero's
hand and a snail a thumb long."""
import numpy as np
from PIL import Image

from bm_inks import CLAY, INDIGO, KRAMA, LOTUS, MARIGOLD, OUTLINE, in_light

BLUE, RUST, CREAM, SHELL = [in_light(ink, 'moat') for ink in (INDIGO, MARIGOLD, LOTUS, CLAY)]
LEGEND = {
    '#': OUTLINE['moat'], 'd': BLUE[2], 'b': BLUE[3], 'l': BLUE[4], 'p': BLUE[5], 'o': RUST[2], 'y': RUST[3], 'w': CREAM[4],
    'f': in_light(KRAMA, 'moat')[3], 's': SHELL[2], 'h': SHELL[4], 'c': SHELL[3], 'g': CREAM[2], 'e': CREAM[1],
}
KINGFISHER = (
    ('..bl.....', '.blb.....', '.b#b#####', 'dbwo.....', 'dlyo.....', 'dbyy.....', '.dyo.....', '.d.f.....'),
    ('.........', '..bl.....', '.blb.....', '.b#b#####', 'dlwo.....', 'dbyy.....', '.dyo.....', '.d.f.....'),
    ('.....bl..', '.....blb.', '#####b#b.', '...bowb..', '...byyb..', '...dyyb..', '....dyd..', '....fd...'),
)
SNAIL = (
    ('..hc...g', '.hsch..g', '.chscgg.', 'egggggg.'),
    ('..hc....', '.hsch..g', '.chscggg', '.eggggg.'),
)


def drawn(rows):
    out = np.zeros((len(rows), max(map(len, rows)), 4), np.uint8)
    for y, row in enumerate(rows):
        for x, letter in enumerate(row):
            if letter in LEGEND:
                out[y, x] = (*np.array(LEGEND[letter]).astype(int), 255)

    return Image.fromarray(out)


def small(kind, frame):
    return drawn((KINGFISHER if kind == 'kingfisher' else SNAIL)[frame])
