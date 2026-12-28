"""Which block each pixel of a cut-stone wall belongs to: thin beds of uneven height, and blocks one,
two or three beds tall set in them so that no joint stands over another and no course runs far.
The field goes round both ways. 0 is a joint, a block is its number."""
import numpy as np

from bc_kit_rubble import worn
from bc_kit_tones import noise


def bed_lines(height, talls, random):
    """The rows the beds start on: heights drawn from `talls` until they fill the picture exactly."""
    while True:
        rows = [0]
        while height - rows[-1] > talls[1]:
            rows.append(rows[-1] + int(random.integers(talls[0], talls[1] + 1)))
        if height - rows[-1] >= talls[0]:
            return np.array([*rows, height])


def free_runs(taken):
    """The open stretches of one bed as (first column, how wide), one of them maybe round the edge."""
    width = len(taken)
    if not taken.any():
        return [(0, width)]

    starts = np.flatnonzero(~taken & np.roll(taken, 1))

    return [(start, int(np.argmax(np.roll(taken, -start)))) for start in starts]


def cuts(start, size, over, spec, random):
    """Cuts one open stretch into widths whose joints stay clear of the joints of the bed over it."""
    least, most = spec['wide']
    best, paid = [size], np.inf
    for _ in range(40):
        made, left = [], size
        while left > most or (left >= 2 * least and random.random() < 0.7):
            wide = int(random.integers(least, min(most, left - least) + 1))
            made.append(wide)
            left -= wide
        made.append(left)

        joints = (start + np.cumsum(made)[:-1]) % len(over)
        cost = sum(over[(joint + np.arange(-3, 4)) % len(over)].sum() for joint in joints)
        if cost < paid:
            best, paid = made, cost

    return best


def blocks(size, spec, seed):
    width, height = size
    random = np.random.default_rng(seed)
    lines = bed_lines(height, spec['beds'], random)
    count = len(lines) - 1
    cells, number = np.zeros((count, width), int), 0
    for bed in range(count):
        above = cells[bed - 1]
        over = (above != np.roll(above, 1)) & (above > 0)
        for start, wide_run in free_runs(cells[bed] > 0):
            x = start
            for wide in cuts(start, wide_run, over, spec, random):
                columns = np.arange(x, x + wide) % width
                deep = int(random.choice((1, 2, 3), p=spec['deep'])) if wide >= spec['wide'][0] else 1
                deep = min(deep, count - bed)
                while deep > 1 and cells[bed:bed + deep, columns].any():
                    deep -= 1
                number += 1
                cells[bed:bed + deep, columns] = number
                x += wide

    return cells[np.searchsorted(lines, np.arange(height), 'right') - 1]


def wavered(labels, reach, lattice, seed):
    """Joints a hand cut: every line wanders a pixel or so."""
    height, width = labels.shape
    size = (width, height)
    across, down = (np.rint(noise(size, lattice, seed + step) * reach).astype(int) for step in (1, 2))
    y, x = np.mgrid[0:height, 0:width]

    return labels[(y + down) % height, (x + across) % width]


def jointed(labels, passes=2):
    """A joint on every block's right and foot, then its corners worn round."""
    edge = (labels != np.roll(labels, -1, 0)) | (labels != np.roll(labels, -1, 1))

    return worn(np.where(edge, 0, labels), passes)


def ashlar(size, spec, seed):
    laid = blocks(size, spec, seed)

    return jointed(wavered(laid, spec.get('waver', 1.1), spec.get('lattice', (15, 11)), seed), spec.get('worn', 2))
