"""The carved band: a cornice stone here and there still has its row of lotus petals. Each length is a
stone of its own with broken ends, so the band comes and goes and never runs a screen through."""
import numpy as np

# one lotus petal and the tip of the one behind it, tones from the carver's shallow relief
PETAL = ('4111651113', '4316445124', '3165443414', '1654543341', '1644543341', '5544543332', '5443433232', '2433332221')


def petals(wide):
    rows = np.array([[float(mark) for mark in row] for row in PETAL]) * 0.8 + 0.6

    return np.tile(rows, (1, wide // rows.shape[1] + 2))[:, :wide]


def fillets(tones, wide):
    return np.repeat(np.array(tones)[:, None], wide, 1)


def carve(tones, labels, box, seed, worn_flat=0.34, relief=1.0):
    """A band laid over whatever stood in `box` (left, top, wide): a lit fillet, the petals, a fillet in
    shade; its stones are as long as they come and a third of them are worn flat."""
    height, width = tones.shape
    random = np.random.default_rng(seed)
    left, top, wide = box
    art = np.vstack([fillets((0.6, 5.4, 3.8), wide), petals(wide), fillets((3.4, 1.3, 0.4), wide)])
    art[1:-1] = np.clip(3 + (art[1:-1] - 3) * relief, 0.6, 6)
    name, x = labels.max() + 1, 0
    names = np.zeros(wide, int)
    while x < wide:
        long = int(random.integers(19, 41))
        long = wide - x if wide - x - long < 12 else long
        worn = random.random() < worn_flat
        part = art[:, x:x + long]
        if worn:
            part[3:11] = 3.1 + (part[3:11] - 3) * 0.3

        part[1:-1] += random.uniform(-0.45, 0.3)
        part[1:-1, 0] += 0.8
        part[:, -1] = 0.5
        names[x:x + long] = name
        name, x = name + 1, x + long

    ends = [(0, random.integers(1, 5, len(art))), (-1, random.integers(1, 5, len(art)))]
    keep = np.ones(art.shape, bool)
    for side, bites in ends:
        for row, bite in enumerate(bites):
            keep[row, :bite if side == 0 else None] &= side != 0
            keep[row, (wide - bite) if side else wide:] &= side == 0

    rows, columns = np.nonzero(keep)
    at = (rows + top) % height, (columns + left) % width
    tones[at] = art[rows, columns]
    labels[at] = names[columns]
