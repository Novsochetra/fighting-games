"""Fig roots that hold the fallen stones together: each looks for the joints as it goes down a wall, lies in
them, and crosses the face of a stone only where that is the short way. So no root ends in the open."""
import numpy as np

from bc_kit_shade_roots import limb

# how far a root may go sideways while it goes down one row, and what a step aside costs it
ASIDE = 5
STEP = 0.3


def cost_of(pile_, random):
    """What a pixel costs to cross: nothing in a joint, more the deeper in a stone; never quite the same."""
    deep = np.clip(pile_['deep'], 0, 7) / 7
    rough = random.uniform(0, 0.25, deep.shape)

    return 0.15 + deep ** 0.7 * 2.2 + rough


def way_down(cost, start, rows):
    """The cheapest way down from `start` over so many rows, as one column for each row."""
    height, width = cost.shape
    (x, y), steps = start, np.arange(-ASIDE, ASIDE + 1)
    paid, came = np.full(width, np.inf), []
    paid[x % width] = 0
    for row in range(1, rows):
        beside = np.stack([np.roll(paid, step) + abs(step) * STEP for step in steps])
        best = beside.argmin(0)
        paid = beside[best, np.arange(width)] + cost[(y + row) % height]
        came.append(steps[best])

    column, way = int(paid.argmin()), []
    for moves in reversed(came):
        way.append(column)
        column = (column - moves[column]) % width

    return np.unwrap([column, *reversed(way)], period=width)


def eased(columns, y, over=5):
    """The way as points half a row apart, its corners rounded as a root would grow."""
    rows = np.arange(len(columns))
    padded = np.pad(columns.astype(float), over, mode='edge')
    soft = np.convolve(padded, np.ones(over * 2 + 1) / (over * 2 + 1), 'valid')
    fine = np.arange(0, len(columns) - 1, 0.25)

    return list(zip(np.interp(fine, rows, soft) + 0.5, y + fine))


def in_joint(pile_, start, reach=9):
    """The joint nearest to a place: roots come out from between two stones."""
    height, width = pile_['deep'].shape
    y, x = np.mgrid[-reach:reach + 1, -reach:reach + 1]
    open_ = pile_['deep'][(start[1] + y) % height, (start[0] + x) % width] < 0
    far = np.where(open_, np.hypot(x, y), 99)
    row, column = np.unravel_index(far.argmin(), far.shape)

    return start[0] + int(x[row, column]), start[1] + int(y[row, column])


def seam_root(out, pile_, start, spec, random):
    """One root with its forks. `spec`: rows it goes down, thick (its radius), forks."""
    start = in_joint(pile_, start) if spec.get('first', True) else start
    points = eased(way_down(cost_of(pile_, random), start, spec['rows']), start[1])
    share = np.linspace(0, 1, len(points))
    knots = 1 + 0.14 * np.sin(share * len(points) * 0.045 + start[0])
    radius = np.maximum(0.45, spec['thick'] * (1 - share ** 1.7 * 0.8) * knots)
    if spec.get('first', True):
        radius *= np.clip(0.3 + np.arange(len(points)) / 44, 0, 1)
    for fork in range(spec.get('forks', 0)):
        at = int(random.uniform(0.12, 0.6) * len(points))
        x, y = points[at]
        off = int(random.choice((-1, 1)) * random.integers(7, 16))
        own = dict(first=False, rows=int((spec['rows'] - (y - start[1])) * random.uniform(0.6, 1.0)),
                   thick=radius[at] * random.uniform(0.35, 0.6), forks=int(spec['forks'] > 2 and fork == 0))
        if own['rows'] > 28:
            branch(out, pile_, ((x, y), off, own), random)

    return limb(out, points, radius, random, wrap_down=True)


def branch(out, pile_, fork, random):
    """A thinner root that leaves its parent sideways and then looks for joints of its own."""
    (x, y), off, own = fork
    turn = np.linspace(0, 1, abs(off) * 3)
    points = list(zip(x + off * turn, y + abs(off) * 0.55 * turn ** 1.6))
    limb(out, points, np.full(len(points), own['thick']), random, wrap_down=True)
    seam_root(out, pile_, (int(round(x + off)), int(round(points[-1][1]))), own, random)
