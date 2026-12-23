"""Which piece of the atlas each half row of a ground takes, as the game's own drawer picks it
(src/render/tiles/auto-pieces.js, auto-courses.js and strip-rims.js). A grid is rows of half a
block, `#` for ground, and the ground runs on past its sides and its foot."""
from dataclasses import dataclass

from bm_kit_atlas import CELL, LAYOUT

UP, RIGHT, DOWN, LEFT = 1, 2, 4, 8
PIECES = ('single', 'colB', 'capL', 'bl', 'colT', 'colM', 'tl', 'l', 'capR', 'br', 'capM', 'b', 'tr', 'r', 't', 'c')
TREADS = {RIGHT: 'halfL', LEFT: 'halfR', RIGHT | LEFT: 'halfM', 0: 'halfOne'}
LIPS = {RIGHT | LEFT: 'lip', RIGHT: 'lipL', LEFT: 'lipR', 0: 'lipOne'}
UPRIGHT = ('l', 'r', 'riserL', 'riserR')


@dataclass(frozen=True)
class Half:
    """Half a course of a column: `first` is its course's own first row, `mask` the sides where the
    course meets more ground, `closed` where this half does."""
    first: int
    mask: int
    lower: bool
    is_top: bool
    is_tread: bool

    @property
    def closed(self):
        foot = 0 if self.lower or self.is_tread else DOWN

        return self.mask | (UP if self.lower else 0) | foot


def places():
    row = column = 0
    found = {}
    for entry in LAYOUT:
        if entry is None:
            row, column = row + 1, 0
        else:
            found[entry[0]] = (row, column, entry[1])
            column += entry[1]

    return found


PLACES = places()


def meets(grid, x, y):
    if not 0 <= x < len(grid[0]) or y >= len(grid):
        return True

    return y >= 0 and grid[y][x] == '#'


def sides_of(grid, x, y):
    return RIGHT * meets(grid, x + 1, y) | LEFT * meets(grid, x - 1, y)


def half_at(grid, x, y):
    top = y
    while top > 0 and meets(grid, x, top - 1):
        top -= 1

    first = y - (y - top) % 2
    rows = 1 + meets(grid, x, first + 1)
    mask = sides_of(grid, x, y) | UP * meets(grid, x, first - 1) | DOWN * meets(grid, x, first + rows)
    is_top = first == top and not mask & UP

    return Half(first, mask, y > first or (rows == 1 and first != top), is_top, rows == 1 and not mask & (UP | DOWN))


def inner_of(grid, x, y, across, half):
    side = LEFT if across < 0 else RIGHT
    onward = DOWN if half.lower else UP
    diagonal = meets(grid, x + across, y + (1 if half.lower else -1))
    if half.mask & onward and half.mask & side and not diagonal:
        return f'inner{"B" if half.lower else "T"}{"L" if across < 0 else "R"}'

    return None


def piece_of(grid, x, y, across, half):
    """The piece at the left (`across` -1) or the right (1) of a half."""
    hand = 'l' if across < 0 else 'r'
    if half.is_tread:
        return TREADS[half.mask & (LEFT | RIGHT)]

    piece = inner_of(grid, x, y, across, half) or PIECES[half.mask]
    if half.is_top and half.mask & DOWN:
        if meets(grid, x + across, half.first):
            return piece if piece.startswith('inner') else 't'

        return f'riser{hand.upper()}' if meets(grid, x + across, half.first + 1) else f't{hand}'

    return hand if piece == 'colM' else piece


def cell_of(atlas, piece, x, first=0):
    row, column, count = PLACES[piece]
    column += (first // 2 if piece in UPRIGHT else x) % count

    return atlas[row * CELL:(row + 1) * CELL, column * CELL:(column + 1) * CELL]
