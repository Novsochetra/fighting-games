"""One painted pixel of a thing to one pixel. The painted pixels of ChatGPT's sheets are four to seven of the picture's own, and no two rows
of them are quite as high: so the lines between them are found thing by thing, where its edges are, and a pixel is what most of it is."""
import numpy as np

# what counts as an edge and how much one counts at the most, and so much magenta in a pixel is the ground of the sheet
EDGE, FULL, GROUND = 40, 160, 90


def pinkness(art):
    return np.minimum(art[..., 0], art[..., 2]) - art[..., 1]


def lines(edges, size, slack, pull):
    """The lines that lie on the most of the edges, each about `size` from the next: no more than `slack` off it, and a step costs `pull`
    times the square of what it is off."""
    height = np.minimum(edges / (np.percentile(edges[edges > 0], 85) + 1e-6), 1.5)
    steps = range(int(np.floor(size - slack)), int(np.ceil(size + slack)) + 1)
    count = len(edges)
    best, before = np.full(count + 1, -1e9), np.zeros(count + 1, int)
    best[:int(np.ceil(size)) + 1] = 0
    for at in range(1, count + 1):
        for step in (step for step in steps if step <= at):
            worth = best[at - step] + height[at - 1] - pull * (step - size) ** 2
            if worth > best[at]:
                best[at], before[at] = worth, at - step

    low = int(count - size)
    found = [low + int(np.argmax(best[low:]))]
    while before[found[-1]]:
        found.append(before[found[-1]])

    return found[::-1]


def colour_of(cell):
    """What a cell is inside its rim, out of the pixels the ground has tinted least; none if most of it is ground."""
    rim = 1 if min(cell.shape[:2]) < 6 else 2
    inner = cell[rim:-rim, rim:-rim] if min(cell.shape[:2]) > 2 * rim else cell
    inner = inner.reshape(-1, 3)
    pink = pinkness(inner)
    if (pink < GROUND).mean() < 0.5:
        return None
    own, pink = inner[pink < GROUND], pink[pink < GROUND]

    return np.median(own[pink <= np.percentile(pink, 60)], axis=0)


def at_its_own_grid(art, box, size, slack=0.9, pull=0.3):
    """A thing of the sheet, clear round it, a painted pixel to a pixel."""
    left, top, past, below = box
    part = art[top:below, left:past].astype(int)
    edges = [np.abs(np.diff(part, axis=axis)).sum(2) for axis in (0, 1)]
    rows, columns = (lines(np.where(edge > EDGE, np.minimum(edge, FULL), 0).sum(1 - axis).astype(float), size, slack, pull)
                     for axis, edge in enumerate(edges))
    out = np.zeros((len(rows) - 1, len(columns) - 1, 4))
    for row, (above, under) in enumerate(zip(rows, rows[1:])):
        for column, (first, next_one) in enumerate(zip(columns, columns[1:])):
            colour = colour_of(part[above:under, first:next_one])
            if colour is not None:
                out[row, column] = (*np.floor(colour), 255)

    return trimmed(out)


def trimmed(piece):
    there = piece[..., 3] > 0
    rows, columns = np.flatnonzero(there.any(1)), np.flatnonzero(there.any(0))

    return piece[rows[0]:rows[-1] + 1, columns[0]:columns[-1] + 1]
