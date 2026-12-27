"""What comes down with him through the gate's roof (`wall/fall-stones`): twelve worn stones out of the paintings of the galleries,
each whole, in sixteen turns on one row of 48 by 48 cells, with its middle in the cell's. Red, sand and wine for the wall he
leaves, brown and umber for the hall he falls into. Where each lay, how it falls and half its height is in the game's
`preah-khan-wall-stones.js`, by its row here.

    ~/flux3-env/bin/python pk_hall_painted_fallen.py
"""
import numpy as np

from pk_hall_painted_chunks import edged, turned
from pk_hall_painted_roof_stones import DUSK, KINDS, halves_of, in_halves, retoned
from pk_hall_painted_west_find import lifted
from pk_wall_painted_cut import lay_on, solid
from pk_wall_painted_pieces import tidied
from pk_wall_painted_save import save
from pk_wall_painted_stones import moved

CELL, TURNS = 48, 16
PARTS, LANDING, OTHER, ROOFS = 'gal-landing-parts', 'gal-landing', 'gal-landing-2', 'gal-roofs-2'
# (painting, a column and row in the stone, kind, half its height as the game has it, and how many columns wider or, with a
# minus, narrower it is than its painting)
STONES = (
    (LANDING, (38, 23), 'tan', 9, 0), (LANDING, (30, 161), 'rust', 9, -4), (PARTS, (176, 17), 'tan', 9, -13),
    (LANDING, (45, 112), 'tan', 5, 0), (PARTS, (28, 128), 'umber', 6, 0), (OTHER, (206, 133), 'rust', 6, 0),
    (PARTS, (334, 80), 'wine', 5, 0), (PARTS, (103, 17), 'tan', 6, -2), (LANDING, (24, 88), 'wine', 7, -1),
    (ROOFS, (103, 174), 'brown', 6, -2), (LANDING, (233, 33), 'umber', 7, -3), (OTHER, (31, 167), 'rust', 8, -1),
)


# half way from the sand to the umber of the wall
KINDS['tan'] = in_halves(np.array(DUSK['sand']) * 0.6 + np.array(DUSK['umber']) * 0.4)
# of the stones' own shade; and these have hardly a mark in their painting, so theirs are so many times as strong
MARKS, FAINT, STRONGER = (1, 3.5), ((176, 17), (103, 17)), 2
# the line round them, in the brown of the wall's joints, and which of its pixels are broken away
LINE, BROKEN = (46, 30, 22), 11


def stone(source, at, kind, half, wider):
    """In the tones of its kind, without the light or the dark along its edges, which would turn with it."""
    high = lifted(source, at).shape[0]
    raw = lifted(source, at, wider, 2 * half + 1 - high)
    own = solid(raw)
    light = 100 * (raw[..., 0] / 100) ** (STRONGER if at in FAINT else 1)
    piece = np.dstack([KINDS[kind][halves_of(light, own)], own * 255.0])

    return retoned(piece, own, lambda tone: min(max(tone, MARKS[0]), MARKS[1]))


def in_a_line(piece):
    """One pixel of the joint's brown at its foot and its right, broken here and there, and hardly any over it."""
    own = solid(piece)
    shade = (moved(own, (1, 0)) | moved(own, (0, 1))) & ~own
    rows, columns = np.nonzero(shade)
    broken = (rows * 3 + columns * 7) % BROKEN == 0
    shade[rows[broken], columns[broken]] = False

    return lay_on(np.dstack([np.full((*own.shape, 3), LINE, float), shade * 255.0]), piece, 0, 0)


def sheet():
    rows = [stone(*one) for one in STONES]

    return np.concatenate([
        np.concatenate([in_a_line(edged(tidied(turned(piece, turn, TURNS, CELL)))) for turn in range(TURNS)], 1) for piece in rows
    ])


if __name__ == '__main__':
    save('fall-stones', sheet(), 48)
