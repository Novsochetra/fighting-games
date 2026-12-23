"""How the game hangs a fringe under a run of undersides: from five rows up in the rim, in from the
rounded corners, and never lower than the tightest column of the run leaves room for."""
from itertools import groupby

import numpy as np

from bm_kit_atlas import CELL, HALF, lay
from bm_kit_rules import meets

ROOT, CLEAR, TIPS = 5, 40, 8


def undersides(grid):
    """Runs of undersides side by side on one row: the row and its columns."""
    for y in range(len(grid) - 1):
        under = [x for x in range(len(grid[0])) if meets(grid, x, y) and not meets(grid, x, y + 1)]
        for _, run in groupby(enumerate(under), lambda place: place[1] - place[0]):
            yield y, [x for _, x in run]


def room_under(grid, x, y):
    rows = 0
    while y + 1 + rows < len(grid) and not meets(grid, x, y + 1 + rows):
        rows += 1

    return max(TIPS, rows * HALF - CLEAR) if y + 1 + rows < len(grid) else 999


def foot_beside(grid, x, y):
    if not meets(grid, x, y):
        return None

    rows = 0
    while y + 1 + rows < len(grid) and meets(grid, x, y + 1 + rows):
        rows += 1

    return rows * HALF


def limits(inward, foot):
    """How low the fringe may hang so many columns in from an end of its run."""
    if foot is None:
        return np.where(inward < 2, 0, 7 + inward * 2)

    return foot + 7 + inward * 2


def hang(canvas, fringe, grid):
    height, width = fringe.shape[:2]
    for y, columns in undersides(grid):
        room = min(room_under(grid, x, y) for x in columns) + ROOT
        across = np.arange(len(columns) * CELL)
        ends = foot_beside(grid, columns[0] - 1, y), foot_beside(grid, columns[-1] + 1, y)
        limit = np.minimum(limits(across, ends[0]), limits(across[::-1], ends[1]))
        rows, top = min(height, room), (y + 1) * HALF - ROOT
        for i in across:
            shown = min(rows, int(limit[i]), len(canvas) - top)
            x = columns[0] * CELL + i
            strip = fringe[height - rows:height - rows + shown, x % width][:, None]
            if shown > 0:
                canvas[top:top + shown, x:x + 1] = lay(canvas[top:top + shown, x:x + 1], strip)
