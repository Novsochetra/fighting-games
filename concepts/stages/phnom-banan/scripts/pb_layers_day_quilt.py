"""A painted landscape grown over a part of it that is not wanted: patches of its own clean fields are
laid from the good side outward, each chosen so that it goes on from what lies there already, and
joined along the line where the two differ least."""
from pb_layers_day_kit import np

TALL, WIDE, JOIN = 34, 46, 14
# how far up or down a patch may move: more, and near fields would lie among far ones
SLIDE = 3
STEP = 3
# what a patch costs for its water, and for each time that its columns were taken before
UNWANTED, AGAIN = 4000, 120


def cheapest_line(cost):
    """For every row of `cost` the column of the cheapest unbroken way down it."""
    total = cost.astype(float).copy()
    for row in range(1, len(total)):
        before = np.pad(total[row - 1], 1, constant_values=np.inf)
        total[row] += np.minimum(np.minimum(before[:-2], before[1:-1]), before[2:])

    line = [int(total[-1].argmin())]
    for row in range(len(total) - 2, -1, -1):
        low = max(line[-1] - 1, 0)
        line.append(low + int(total[row, low:line[-1] + 2].argmin()))

    return np.array(line[::-1])


def taken(difference, laid):
    """Which pixels of the patch are kept: left of its cheapest way through what lies on its right, and
    under the one through what lies above it."""
    keep = np.ones(laid.shape, bool)
    right = laid[:, -JOIN:]
    if right.any():
        line = cheapest_line(np.where(right, difference[:, -JOIN:], 0))
        keep[:, -JOIN:] = np.arange(JOIN) <= line[:, None]

    above = laid[:JOIN]
    if above[:, 0].any():
        line = cheapest_line(np.where(above, difference[:JOIN], 0).T)
        keep[:JOIN] &= np.arange(JOIN)[:, None] >= line[None, :]

    return keep | ~laid


def candidates(clean, spot):
    """Where a whole clean patch can be taken from, near the same height."""
    top, tall, wide = spot
    for row in range(max(0, top - SLIDE), min(clean.shape[0] - tall, top + SLIDE) + 1):
        for x in range(0, clean.shape[1] - wide, STEP):
            if clean[row:row + tall, x:x + wide].all():
                yield row, x


def grow(values, clean, source, unwanted, seed=3):
    """`values` with everything not `clean` painted anew from what is `source`; a patch with much of
    what is `unwanted` in it is taken only where nothing else goes on from its neighbour."""
    out, laid = values.astype(float).copy(), clean.copy()
    chance = np.random.default_rng(seed)
    # turned round, the same fields give twice as many patches that are not alike
    values, source, unwanted = (np.concatenate([one, one[:, ::-1]], axis=1) for one in (values, source, unwanted))
    used = np.zeros(source.shape[1])
    first = int(np.flatnonzero(~clean.all(axis=1)).min()) - JOIN + 4

    for top in range(first, clean.shape[0] - JOIN, TALL - JOIN):
        tall = min(TALL, clean.shape[0] - top)
        while not laid[top:top + tall].all():
            # the patch's right end reaches `JOIN` over the edge of what is there
            edge = int(np.flatnonzero(~laid[top:top + tall].all(axis=0)).max()) + 1
            x = max(0, edge + JOIN - WIDE)
            box = (slice(top, top + tall), slice(x, x + WIDE))
            there = laid[box]
            best = []
            for row, column in candidates(source, (top, tall, WIDE)):
                patch = values[row:row + tall, column:column + WIDE]
                apart = np.abs(out[box] - patch).sum(axis=-1)
                part = (slice(row, row + tall), slice(column, column + WIDE))
                worst = apart[there].mean() + AGAIN * used[part[1]].mean() + 4 * abs(row - top)
                worst += UNWANTED * unwanted[part].mean()
                best.append((worst + chance.random(), row, column))

            _, row, column = min(best)
            patch = values[row:row + tall, column:column + WIDE]
            keep = taken(np.abs(out[box] - patch).sum(axis=-1), there)
            out[box] = np.where(keep[..., None], patch, out[box])
            laid[box] = True
            used[column:column + WIDE] += 1

    return out
