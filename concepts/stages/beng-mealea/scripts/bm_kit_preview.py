"""A ground laid from a kit's three pictures by the rules of the game's strip drawer
(src/render/tiles/strip-*.js), so a kit can be judged before it goes in."""
import numpy as np
from PIL import Image

from bm_kit_atlas import CELL, HALF, lay
from bm_kit_fringe_run import hang
from bm_kit_rules import DOWN, LEFT, LIPS, RIGHT, UP, cell_of, half_at, meets, piece_of, sides_of

# how far inside an open side the wall stops, under the rim; less at a top, which is walked on
INSET, TOP_INSET = 4, 2
# a stair, a terrace over a hollow, a pillar, treads in the air, a floating block and a pit
TEST_GROUND = (
    '..................................',
    '..................................',
    '........................####......',
    '........................####......',
    '..........##########..............',
    '..........##########..............',
    '.........###########..............',
    '.........###########.....###......',
    '........############..............',
    '........####.....###..............',
    '.......#####.....###...........###',
    '.......####......###.#.........###',
    '######.####......###.#........####',
    '##########.......###.#........####',
    '##########.......###.#.......#####',
    '##########.......###.#.......#####',
    '#######################....#######',
    '#######################....#######',
    '##################################',
    '##################################',
)


def lay_wall(canvas, fill, spot, closed):
    x, y = spot
    inset = lambda side: 0 if closed & side else INSET
    top = 0 if closed & UP else TOP_INSET
    rows = np.arange(y * HALF + top, (y + 1) * HALF - inset(DOWN))
    columns = np.arange(x * CELL + inset(LEFT), (x + 1) * CELL - inset(RIGHT))
    canvas[np.ix_(rows, columns)] = fill[np.ix_(rows % len(fill), columns % fill.shape[1])]


def lay_half(canvas, pictures, grid, spot):
    x, y = spot
    half = half_at(grid, x, y)
    lay_wall(canvas, pictures['fill'], spot, half.closed)

    for i, across in enumerate((-1, 1)):
        piece = piece_of(grid, x, y, across, half)
        if piece != 'c':
            part = slice(HALF * half.lower, HALF * half.lower + HALF), slice(HALF * i, HALF * i + HALF)
            left = x * CELL + HALF * i
            area = slice(y * HALF, (y + 1) * HALF), slice(left, left + HALF)
            canvas[area] = lay(canvas[area], cell_of(pictures['kit'], piece, x, half.first)[part])


def lips(canvas, kit, grid):
    for y, row in enumerate(grid):
        for x, mark in enumerate(row):
            if mark == '#' and y > 1 and not meets(grid, x, y - 1):
                area = slice((y - 2) * HALF, y * HALF), slice(x * CELL, (x + 1) * CELL)
                canvas[area] = lay(canvas[area], cell_of(kit, LIPS[sides_of(grid, x, y)], x))


def shade_down(canvas, grid, colour, most):
    """The ground eases into its shade from a course and a half under its top."""
    columns = [''.join(column) for column in zip(*grid)]
    tops = np.array([column.find('#') if '#' in column else len(grid) for column in columns]) * HALF
    weights = 7 - np.abs(np.arange(-6, 7))
    base = np.convolve(np.pad(tops, 6, mode='edge'), weights / weights.sum(), 'valid').repeat(CELL)
    depth = np.arange(len(canvas))[:, None] - base[None]
    share = (np.clip((depth - 24) / 48, 0, 1) * most * (canvas[..., 3] > 0))[..., None]
    canvas[..., :3] = (canvas[..., :3] * (1 - share) + np.array(colour) * share).round()


def ground(pictures, shade, grid=TEST_GROUND, depth=0.34):
    """A ground as a picture. `pictures` has the `kit`, the `fill` and the `fringe`; a row of `grid` is
    half a block."""
    pictures = {part: np.asarray(picture.convert('RGBA')) for part, picture in pictures.items()}
    canvas = np.zeros((len(grid) * HALF, len(grid[0]) * CELL, 4), np.uint8)
    for y, row in enumerate(grid):
        for x, mark in enumerate(row):
            if mark == '#':
                lay_half(canvas, pictures, grid, (x, y))

    hang(canvas, pictures['fringe'], grid)
    shade_down(canvas, grid, shade, depth)
    lips(canvas, pictures['kit'], grid)

    return Image.fromarray(canvas)
