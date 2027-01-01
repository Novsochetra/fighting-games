"""The painted earth made to go on without an end downward: its last rows run on over its first ones, cut along the winding
line where the two are most alike, so the cut goes round the stones. For Pixelize's tile set 7 (`wall`).

    chatgpt/ground/road-earth-cut.png

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python road_earth.py
"""
import numpy as np
from PIL import Image

from sd_art import MISSION

GROUND = MISSION / 'chatgpt/ground'
# painted pixels in a game pixel, and how many rows of game pixels lie over each other
CELL = 4
OVER = 48
REACH = 2


def cells_of(picture):
    small = picture.resize((picture.width // CELL, picture.height // CELL), Image.BOX)

    return np.asarray(small).astype(float)


def winding(cost, start):
    """The cheapest way across, one row for each column, that ends on the row it starts on."""
    rows, columns = cost.shape
    best = np.full(cost.shape, np.inf)
    best[start, 0] = cost[start, 0]
    came = np.zeros(cost.shape, int)
    for column in range(1, columns):
        for row in range(rows):
            near = np.arange(max(0, row - REACH), min(rows, row + REACH + 1))
            came[row, column] = near[np.argmin(best[near, column - 1])]
            best[row, column] = cost[row, column] + best[came[row, column], column - 1]

    way = [start]
    for column in range(columns - 1, 0, -1):
        way.append(came[way[-1], column])

    return best[start, -1], way[::-1]


if __name__ == '__main__':
    painted = Image.open(GROUND / 'road-earth.png').convert('RGB')
    cells = cells_of(painted)
    first, last = cells[:OVER], cells[-OVER:]
    cost = np.abs(first - last).sum(-1) ** 1.5
    _, way = min((winding(cost, start) for start in range(4, OVER - 4)), key=lambda found: found[0])

    pixels = np.asarray(painted)
    out = pixels[: -OVER * CELL].copy()
    for column, row in enumerate(way):
        across = slice(column * CELL, (column + 1) * CELL)
        out[: row * CELL, across] = pixels[-OVER * CELL :][: row * CELL, across]

    Image.fromarray(out).save(GROUND / 'road-earth-cut.png')
    print(out.shape)
