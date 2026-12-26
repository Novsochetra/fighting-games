"""Two lengths of one wall as one: laid over each other and parted along the line where they agree best."""
import numpy as np


def seam(cost):
    paid = cost.astype(float).copy()
    for y in range(1, len(paid)):
        before = np.pad(paid[y - 1], 1, constant_values=np.inf)
        paid[y] += np.minimum(np.minimum(before[:-2], before[1:-1]), before[2:])

    at = [int(paid[-1].argmin())]
    for y in range(len(paid) - 2, -1, -1):
        low = max(0, at[-1] - 1)
        at.append(low + int(paid[y][low : at[-1] + 2].argmin()))

    return at[::-1]


def joined(left, right, width, lap=24):
    # `left`'s left end and `right`'s right end, `width` wide in all
    rows = left.shape[0]
    wall = np.zeros((rows, width, 4), int)
    best = None
    for start in range(lap, width - lap):
        left_lap = left[:, start : start + lap]
        right_lap = right[:, right.shape[1] - width + start :][:, :lap]
        if left_lap.shape[1] < lap or right.shape[1] - width + start < 0:
            continue

        cost = np.abs(left_lap - right_lap).sum(axis=2)
        line = seam(cost)
        price = cost[np.arange(rows), line].sum()
        if best is None or price < best[0]:
            best = (price, start, line)

    _, start, line = best
    for y in range(rows):
        cut = start + line[y]
        wall[y, :cut] = left[y, :cut]
        wall[y, cut:] = right[y, right.shape[1] - width + cut :]

    return wall


def closer(part, columns, less, lap=6):
    # `less` columns narrower, taken out between two of its columns where nobody sees it
    if not less:
        return part

    rows = part.shape[0]
    best = None
    for start in range(columns[0], columns[1] - less - lap + 1):
        cost = np.abs(part[:, start : start + lap] - part[:, start + less : start + less + lap]).sum(axis=2)
        line = seam(cost)
        price = cost[np.arange(rows), line].sum()
        if best is None or price < best[0]:
            best = (price, start, line)

    _, start, line = best
    narrow = np.zeros((rows, part.shape[1] - less, 4), int)
    for y in range(rows):
        cut = start + line[y]
        narrow[y] = np.concatenate([part[y, :cut], part[y, cut + less :]])

    return narrow


def shorter(part, rows, less, lap=4):
    return closer(part.swapaxes(0, 1), rows, less, lap).swapaxes(0, 1)


def grown(part, rows, more, lap=4):
    # `more` rows deeper: what lies between the two rows comes once more, parted where nobody sees it
    twice = np.concatenate([part[: rows[1]], part[rows[0] :]])

    return shorter(twice, (max(0, rows[0] - lap), rows[1] + rows[1] - rows[0]), rows[1] - rows[0] - more, lap)


def taller(part, row, more):
    # `more` rows deeper: the rows over `row` come once more under themselves
    return np.concatenate([part[:row], part[row - more : row], part[row:]])


def boxed(part, columns, rows):
    # what lies in the box, alone on a sheet of the same rows from its top to its foot
    return part[slice(*rows), slice(*columns)].copy()
