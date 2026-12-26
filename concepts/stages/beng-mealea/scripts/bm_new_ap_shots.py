"""One frame of the Ap's sheet: a painted picture of her, hung by the middle of her face, and what the game
asks of it: where her irises are and where her chin ends, from that middle."""
from dataclasses import dataclass

import numpy as np

from bm_new_ap_cells import cell, face_of
from bm_new_ap_inks import CLEAR, STRANDS, inked

SIZE = (256, 176)
MIDDLE = (128, 80)

# her near iris, and how far before it the far one is (0 while it is out of sight); a picture that is not here
# has her eyes shut or turned away
IRISES = {
    **{('idle', i): (-3, -2, 11) for i in (1, 2, 3, 5, 6)},
    **{('drift', i): (-3, -3, 12) for i in range(1, 7)},
    ('swoop', 1): (-3, -1, 11),
    ('swoop', 2): (0, 0, 0),
    ('swoop', 3): (3, -4, 0),
    ('swoop', 4): (4, -5, 0),
    ('swoop', 5): (3, -5, 0),
    ('swoop', 6): (0, 0, 0),
    ('lash', 2): (-3, -1, 11),
    ('lash', 4): (-3, -1, 10),
    ('lash', 5): (-3, -1, 10),
    ('lash', 6): (-4, -2, 10),
    **{('level', i): (-4, 0, 11) for i in (1, 2, 3)},
    ('level', 4): (-3, -3, 13),
    **{('strike', i): (-3, -1, 11) for i in range(1, 5)},
    **{('rise', i): (-3, -3, 11) for i in (1, 2, 5)},
    **{('rise', i): (-2, -4, 12) for i in (3, 4)},
    ('dark', 5): (-4, -3, 0),
    ('thorns', 1): (-7, -1, 0),
    ('thorns', 5): (-6, -3, 0),
}
CHINS = {
    'idle': [(1, 18)] * 6,
    'drift': [(2, 18)] * 6,
    'swoop': [(1, 18), (4, 18), (0, 15), (-2, 13), (-3, 13), (3, 18)],
    'lash': [(1, 18), (1, 18), (-2, 14), (1, 17), (0, 17), (2, 17)],
    'strike': [(3, 18)] * 4,
    'rise': [(3, 18)] * 6,
    'dark': [(3, 18), (5, 17), (3, 18), (12, 13), (3, 17), (0, 19)],
    'thorns': [(10, 16), (3, 19), (3, 19), (8, 15), (4, 18), (4, 19)],
    # the last two are the ends of her hair alone
    'level': [(2, 18)] * 3 + [(4, 18)] * 3,
    'home': [(3, 18), (3, 18), (3, 14), (0, 12), (0, 12), (0, 6)],
    'small': [(3, 18), (3, 18), (0, 14), (0, 12), (0, 6), (0, 4)],
}


@dataclass(frozen=True)
class Shot:
    """`at` moves her from her spot, `looks` is the picture her face is taken from, `lines` keeps only the light
    strands of her hair, and `tips` only the ends of them, from the middle of the picture on."""

    name: str
    number: int
    at: tuple = (0, 0)
    looks: tuple = None
    lines: bool = False
    tips: bool = False
    mirrored: bool = False


def with_face(grid, middle, looks):
    """The same picture of her with the face of another one: both are hung by the middle of it."""
    other, (x, y) = inked(*looks)
    rows, columns = np.nonzero(face_of(cell(*looks)[0]))
    grid[rows - y + middle[1], columns - x + middle[0]] = other[rows, columns]

    return grid


def tips_of(grid, first):
    """The ends of the locks from a column on, each lock begun at a place of its own: a straight cut shows."""
    rows, columns = np.indices(grid.shape)

    return np.where(columns >= first + rows // 3 * 5 % 7, grid, CLEAR)


def frame(shot):
    grid, (x, y) = inked(shot.name, shot.number)
    if shot.looks:
        grid = with_face(grid, (x, y), shot.looks)

    if shot.lines:
        grid = np.where(np.isin(grid, STRANDS), grid, CLEAR)

    if shot.tips:
        grid = tips_of(grid, x)

    if shot.mirrored:
        grid, x = grid[:, ::-1], grid.shape[1] - 1 - x

    left, top = MIDDLE[0] + shot.at[0] - x, MIDDLE[1] + shot.at[1] - y
    rows, columns = np.nonzero(grid)
    down, across = rows + top, columns + left
    if min(down.min(), across.min()) < 1 or down.max() > SIZE[1] - 2 or across.max() > SIZE[0] - 2:
        raise ValueError(f'{shot} does not fit its frame: {across.min()}..{across.max()}, {down.min()}..{down.max()}')

    placed = np.zeros(SIZE[::-1], np.uint8)
    placed[down, across] = grid[rows, columns]

    return placed


def eyes_of(shot):
    spot = None if shot.lines else IRISES.get(shot.looks or (shot.name, shot.number))
    if not spot:
        return None

    x, y, far = spot
    x += shot.at[0]

    return [-x - far if shot.mirrored else x, y + shot.at[1], far]


def chin_of(shot):
    x, y = CHINS[shot.name][shot.number - 1]
    x += shot.at[0]

    return [-x if shot.mirrored else x, y + shot.at[1]]
