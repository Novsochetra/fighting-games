"""The autotile rule the test maps are laid by, the same one the game's drawer follows: a solid cell
takes the piece its four sides call for, an inner corner's quarter goes where both sides of a
corner are solid and its diagonal is not, a lip stands in the open cell over a top, roots hang in
the open cell under a bottom, and the back wall fills a cave's open cells.
"""
import json

import numpy as np
from PIL import Image

from at_source import NOTES

CELL = 16
HALF = 8
# (north, east, south, west) solid -> piece
BY_SIDES = {
    (0, 0, 0, 0): 'single', (0, 1, 0, 0): 'capL', (0, 1, 0, 1): 'capM', (0, 0, 0, 1): 'capR',
    (0, 0, 1, 0): 'colT', (1, 0, 1, 0): 'colM', (1, 0, 0, 0): 'colB',
    (0, 1, 1, 0): 'tl', (0, 1, 1, 1): 't', (0, 0, 1, 1): 'tr',
    (1, 1, 1, 0): 'l', (1, 1, 1, 1): 'c', (1, 0, 1, 1): 'r',
    (1, 1, 0, 0): 'bl', (1, 1, 0, 1): 'b', (1, 0, 0, 1): 'br',
}
# quarter (row, column): its vertical side, its horizontal side, its diagonal, its inner corner
QUARTERS = {
    (0, 0): ((0, -1), (-1, 0), (-1, -1), 'innerTL'), (0, 1): ((0, -1), (1, 0), (1, -1), 'innerTR'),
    (1, 0): ((0, 1), (-1, 0), (-1, 1), 'innerBL'), (1, 1): ((0, 1), (1, 0), (1, 1), 'innerBR'),
}
ODD_STONE = 3
# lit from above: a cell two or three courses under its open top a step darker, four or more two
# steps, toward the kit's shade (the engine's depthShade with these numbers)
DEPTH_STEPS = ((4, 2), (2, 1))
DEPTH_SHADE = 0.16
LIP_OVER = {'tl': 'lipL', 'capL': 'lipL', 'tr': 'lipR', 'capR': 'lipR', 'single': 'lipOne', 'colT': 'lipOne'}


def kit(path):
    image = np.asarray(Image.open(path).convert('RGBA'))
    places = json.loads((NOTES / f'{path.stem}.json').read_text())['pieces']

    def cell(name, seed):
        # one fill in three is an odd stone, when the kit has them
        if name == 'c' and 'c2' in places and seed % ODD_STONE == 0:
            name, seed = 'c2', seed // ODD_STONE
        column, row = places[name][seed % len(places[name])]

        return image[row * CELL:(row + 1) * CELL, column * CELL:(column + 1) * CELL]

    return cell, places


def seed_of(x, y):
    value = (x * 73856093) ^ (y * 19349663)

    return (value ^ (value >> 7)) & 0xFFFF


def solid(grid, x, y):
    return 0 <= y < len(grid) and 0 <= x < len(grid[0]) and grid[y][x] == '#' or y >= len(grid)


def piece_at(grid, x, y):
    sides = tuple(int(solid(grid, x + dx, y + dy)) for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0)))

    return BY_SIDES[sides]


def paste(canvas, cell, x, y):
    alpha = cell[..., 3:4] / 255.0
    area = canvas[y:y + cell.shape[0], x:x + cell.shape[1]]
    area[..., :3] = cell[..., :3] * alpha + area[..., :3] * (1 - alpha)
    area[..., 3] = np.maximum(area[..., 3], cell[..., 3])


def solid_cell(canvas, cell, grid, x, y):
    seed = seed_of(x, y)
    paste(canvas, cell(piece_at(grid, x, y), seed), x * CELL, y * CELL)
    for (row, column), (vertical, horizontal, diagonal, inner) in QUARTERS.items():
        sides = solid(grid, x + vertical[0], y + vertical[1]) and solid(grid, x + horizontal[0], y + horizontal[1])
        if sides and not solid(grid, x + diagonal[0], y + diagonal[1]):
            quarter = cell(inner, seed)[row * HALF:(row + 1) * HALF, column * HALF:(column + 1) * HALF]
            paste(canvas, quarter, x * CELL + column * HALF, y * CELL + row * HALF)


def open_cell(canvas, cell, places, grid, x, y):
    seed = seed_of(x, y)
    if grid[y][x] == 'B':
        paste(canvas, cell('back', seed), x * CELL, y * CELL)
    if 'hang' in places and y > 0 and solid(grid, x, y - 1):
        paste(canvas, cell('hang', seed), x * CELL, y * CELL)


def lips(canvas, cell, grid):
    for y, line in enumerate(grid):
        for x, mark in enumerate(line):
            if mark == '#' and not solid(grid, x, y - 1) and y > 0:
                name = LIP_OVER.get(piece_at(grid, x, y), 'lip')
                paste(canvas, cell(name, seed_of(x, y)), x * CELL, (y - 1) * CELL)


def depth_steps(grid, x, y):
    depth = 0
    while y - depth - 1 >= 0 and solid(grid, x, y - depth - 1):
        depth += 1

    return next((steps for least, steps in DEPTH_STEPS if depth >= least), 0)


def shaded(canvas, grid, x, y, shade):
    steps = depth_steps(grid, x, y)
    if steps and shade is not None:
        area = canvas[y * CELL:(y + 1) * CELL, x * CELL:(x + 1) * CELL, :3]
        area[...] = area * (1 - steps * DEPTH_SHADE) + np.array(shade) * steps * DEPTH_SHADE


def laid(grid, kit_path, shade=None):
    cell, places = kit(kit_path)
    canvas = np.zeros((len(grid) * CELL, len(grid[0]) * CELL, 4), dtype=np.float64)
    for y, line in enumerate(grid):
        for x, mark in enumerate(line):
            if mark == '#':
                solid_cell(canvas, cell, grid, x, y)
                shaded(canvas, grid, x, y, shade)
            else:
                open_cell(canvas, cell, places, grid, x, y)
    lips(canvas, cell, grid)

    return np.clip(np.rint(canvas), 0, 255).astype(np.uint8)
