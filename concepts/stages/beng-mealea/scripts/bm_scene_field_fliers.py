"""What drifts and flies over the Rubble Field's stones: leaves of the odd stones' own ochre and rust, so that none is taken
for a spark or a hit, turning over as they come down; and the dragonfly of its pools, blue, with wings of dull gold."""
import numpy as np
from PIL import Image

from bm_kit_matter import ramp
from bm_life_dragonfly import HOVER
from bm_life_grid import grids, key

LEAVES = {'ochre': ramp('#5d4420', '#a57a30', '#d8ab4e'), 'rust': ramp('#4f3020', '#8d5230', '#b9794a')}
# a turn: its face, the same on edge, its darker back. d its stalk and shade, m the blade, l where it is lit
TURN = (
    ('.ll.', 'dmml', '.dm.'), ('..ll', '.mml', 'dm..'), ('..l.', '..m.', '.dm.'), ('.mm.', 'dmml', '.d..'), ('....', 'dmmm', '...l'),
    ('ll..', 'mml.', '..md'),
)
BODY = ramp('#1c3448', '#27506a', '#3a7488', '#6fb0b0')
WINGS = ramp('#7f7a4c', '#a9a162', '#cfc588')
DRAGONFLY = key(
    r=BODY[1], R=BODY[2], O=BODY[3], d=BODY[0], D=BODY[0], w=WINGS[1], W=WINGS[2], a=WINGS[0], e=BODY[0],
)


def leaf(rows, tones):
    out = np.zeros((len(rows), len(rows[0]), 4), np.uint8)
    for y, row in enumerate(rows):
        for x, letter in enumerate(row):
            if letter != '.':
                out[y, x] = (*tones['dml'.index(letter)].astype(int), 255)

    return Image.fromarray(out)


FALLING = {f'field-leaf-{name}-{i}': lambda rows=rows, tones=tones: leaf(rows, tones)
           for name, tones in LEAVES.items() for i, rows in enumerate(TURN)}
DRAGONFLIES = {f'field-dragonfly-{i}': lambda i=i: grids(HOVER, DRAGONFLY)[i] for i in range(len(HOVER))}
