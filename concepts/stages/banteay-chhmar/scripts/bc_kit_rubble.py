"""Which stone each pixel of a rubble wall belongs to: a few boulders set first, then middling stones
between them, then chips in what is left, so sizes differ as they do in a wall built by hand and no
course or grid can be read. The field goes round both ways. 0 is a joint, a stone is its number."""
import numpy as np

from bc_kit_tones import around, noise


def wrapped(gap, size):
    return (gap + size / 2) % size - size / 2


def strewn(size, kinds, seed):
    """`kinds` are (tries, half width, half height, how close), the biggest first: (x, y, rx, ry, turn)."""
    width, height = size
    random = np.random.default_rng(seed)
    spots = np.zeros((0, 5))
    for tries, wide, tall, close in kinds:
        for _ in range(tries):
            grow = random.uniform(0.8, 1.22)
            spot = np.array([random.uniform(0, width), random.uniform(0, height),
                             wide * grow * random.uniform(0.85, 1.2), tall * grow, random.uniform(-0.24, 0.24)])
            across = wrapped(spots[:, 0] - spot[0], width) / (spots[:, 2] + spot[2])
            down = wrapped(spots[:, 1] - spot[1], height) / (spots[:, 3] + spot[3])
            if not len(spots) or (np.abs(across) ** 2.4 + np.abs(down) ** 2.4).min() > close ** 2.4:
                spots = np.vstack([spots, spot])

    return spots


def nearest(size, spots, warp, seed, square=2.7):
    """The nearest stone of every pixel and how much nearer it is than the next, in pixels."""
    width, height = size
    first, second = np.full((height, width), 9.0), np.full((height, width), 9.0)
    mine, reach = np.zeros((height, width), int), np.ones((height, width))
    bend_x, bend_y = (warp * noise(size, (9, 9), seed + step) for step in (1, 2))
    for number, (x, y, wide, tall, turn) in enumerate(spots, 1):
        columns = np.arange(int(x - wide * 2.4), int(x + wide * 2.4) + 1)
        rows = np.arange(int(y - tall * 2.4), int(y + tall * 2.4) + 1)
        at = np.ix_(rows % height, columns % width)
        across, down = columns[None] - x + bend_x[at], rows[:, None] - y + bend_y[at]
        along, over = across * np.cos(turn) + down * np.sin(turn), down * np.cos(turn) - across * np.sin(turn)
        far = (np.abs(along / wide) ** square + np.abs(over / tall) ** square) ** (1 / square)
        near = far < first[at]
        second[at] = np.where(near, first[at], np.minimum(second[at], far))
        first[at] = np.where(near, far, first[at])
        mine[at] = np.where(near, number, mine[at])
        reach[at] = np.where(near, (wide + tall) / 2, reach[at])

    return mine, (second - first) * reach / 2


def worn(labels, passes=2, least=5):
    """Corners round off: a pixel with too few of its own stone round it goes to the joint."""
    out = labels.copy()
    for _ in range(passes):
        out = np.where((around(out) == out).sum(0) >= least, out, 0)

    return out


def rubble(size, kinds, seed, joint=0.55, warp=1.5):
    mine, gap = nearest(size, strewn(size, kinds, seed), warp, seed)

    return worn(np.where(gap > joint, mine, 0))
