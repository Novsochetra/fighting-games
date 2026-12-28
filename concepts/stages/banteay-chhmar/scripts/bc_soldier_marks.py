"""What makes the wall's soldiers stone of that wall: lichen, a crack with light in it and lit eyes,
put on every pose at the same places of the body, so none of them flickers from frame to frame.
"""
import numpy as np

from bc_soldier_board import AMBER, EMBER, MOSS, MOSS_DARK, RUST, RUST_DARK, WHITE_HOT
from bc_soldier_cut import CLEAR, CREASE, Grid

# outline, then stone from its crease to its edge in the light: the gallery wall's grey-buff, with
# more between dark and light, as he stands in front of it
STONE = [(43, 54, 58), (62, 75, 77), (87, 97, 92), (117, 123, 109), (150, 151, 129), (184, 181, 151), (221, 214, 180)]
COLOURS = [
    *STONE,
    (14, 19, 23),
    (122, 78, 46), (178, 118, 66),
    (66, 82, 54), (108, 120, 70),
    (206, 112, 42), (250, 186, 84), (255, 242, 190),
]

# a patch's cells, along and up, as a flake of lichen lies: an uneven edge, no round spot
FLAKES = {
    'wide': [(0, 0), (1, 0), (2, 0), (3, 0), (1, 1), (2, 1), (4, 1), (0, -1), (1, -1), (5, 0), (3, -1)],
    'long': [(0, 0), (0, 1), (1, 1), (0, 2), (1, 2), (0, 3), (1, 0), (-1, 0), (1, 4), (0, -1)],
    'small': [(0, 0), (1, 0), (1, 1), (2, 0), (0, -1)],
}
LICHEN = {'rust': (RUST_DARK, RUST), 'moss': (MOSS_DARK, MOSS)}
# a tone this light takes the lichen's light colour
LIT = 4
# he looks ahead under a carved brow
EYES = {'asleep': (CREASE, 1), 'lit': (EMBER, AMBER), 'bright': (AMBER, WHITE_HOT)}
CRACKS = {
    'chest': [(0, 0, 0), (1, -1, 1), (1, -2, 2), (2, -3, 2), (2, -4, 1), (3, -5, 0)],
    # over a whole shield, or a drum's skin
    'slab': [(3, 8, 0), (3, 7, 0), (2, 6, 1), (2, 5, 1), (1, 4, 1), (1, 3, 2), (0, 2, 2), (0, 1, 2), (1, 0, 2), (1, -1, 2),
             (2, -1, 1), (3, -2, 1), (3, -3, 1), (4, -4, 0), (4, -5, 0), (-1, 1, 1), (-2, 0, 1), (-3, -1, 0)],
}


def cell_at(grid, along, up):
    row, column = grid.up - 1 - up, grid.ahead + along
    inside = 0 <= row < grid.tones.shape[0] and 0 <= column < grid.tones.shape[1]

    return (row, column) if inside and grid.tones[row, column] != CLEAR else None


def flaked(grid, spot, kind, shape):
    dark, light = LICHEN[kind]
    for along, up in FLAKES[shape]:
        cell = cell_at(grid, spot[0] + along, spot[1] + up)
        if cell and CREASE < grid.tones[cell] < 7:
            grid.tones[cell] = light if grid.tones[cell] >= LIT else dark


def eyed(grid, spot, look):
    for along, ink in enumerate(EYES[look]):
        cell = cell_at(grid, spot[0] + along, spot[1])
        if cell:
            grid.tones[cell] = ink


def cracked(grid, spot, look, shape):
    """Dark at its ends, and light in its middle once he is awake."""
    inks = {'asleep': (0, 0, 0), 'lit': (0, EMBER, AMBER), 'bright': (EMBER, AMBER, WHITE_HOT)}[look]
    for along, up, heat in CRACKS[shape]:
        cell = cell_at(grid, spot[0] + along, spot[1] + up)
        if cell:
            grid.tones[cell] = inks[heat]


def marked(grid, marks, look='lit'):
    """`marks`: { 'eye': cell, 'crack': cell, 'over': a crack's name, 'flakes': [(cell, kind, shape)] },
    cells as (along, up)."""
    out = Grid(np.array(grid.tones), grid.ahead, grid.up)
    for spot, kind, shape in marks.get('flakes', []):
        flaked(out, spot, kind, shape)

    if 'crack' in marks:
        cracked(out, marks['crack'], look, marks.get('over', 'chest'))

    if 'eye' in marks:
        eyed(out, marks['eye'], look)

    return out
