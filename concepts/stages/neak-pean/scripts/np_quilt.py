"""Taking courses out of a wall without a visible joint: the part above (or left of) the cut moves
over the part below it, and the two meet along the line where they differ least, mostly a mortar
line. Works on finished pixels, so nothing is resampled. Copied from Phnom Da's `pd_quilt.py`.
"""
import numpy as np
from PIL import Image

STEP_COST = 8
CLEAR_COST = 3


def moved(values, down, across):
    out = np.zeros_like(values)
    height, width = values.shape[:2]
    to_x, from_x = max(across, 0), max(-across, 0)
    out[down:, to_x:width - from_x] = values[:height - down, from_x:width - to_x]

    return out


def difference(upper, lower):
    apart = np.abs(upper.astype(int) - lower.astype(int))
    cost = apart[..., :3].sum(axis=2) + CLEAR_COST * apart[..., 3]

    return (cost + np.roll(cost, -1, axis=0)).astype(float)


def cheapest_line(cost):
    """The row of each column on the cheapest way across `cost`, a row up or down a column."""
    height, width = cost.shape
    total = cost.copy()
    back = np.zeros((height, width), int)
    for x in range(1, width):
        before = total[:, x - 1]
        ways = np.stack([
            np.append(before[1:], np.inf) + STEP_COST,
            before,
            np.append(np.inf, before[:-1]) + STEP_COST,
        ])
        best = ways.argmin(axis=0)
        total[:, x] += ways[best, range(height)]
        back[:, x] = 1 - best

    line = [int(total[:, -1].argmin())]
    for x in range(width - 1, 0, -1):
        line.append(line[-1] + back[line[-1], x])

    return line[::-1]


def shorter(picture, rows, between, across=0):
    """`rows` fewer rows of the picture, taken out somewhere in the rows `between`; what stands
    above comes down, and `across` with it. The picture keeps its size and its foot."""
    values = np.asarray(picture)
    upper = moved(values, rows, across)
    top = between[0] + rows
    line = cheapest_line(difference(upper, values)[top:between[1]])
    out = values.copy()
    for x, row in enumerate(line):
        out[:top + row + 1, x] = upper[:top + row + 1, x]

    return Image.fromarray(out)


def narrower(picture, columns, between):
    """The same for columns: what stands left of the cut comes right."""
    turned = picture.transpose(Image.Transpose.TRANSPOSE)

    return shorter(turned, columns, between).transpose(Image.Transpose.TRANSPOSE)
