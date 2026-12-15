"""The hoist ride's sea cliff (round-3 review rows 15 and 16). The cliff pictures were cut narrow
and carried to the screen's edge by mirroring their last columns, and the Hill's skirt laid them
side by side, so ruled seams, mirrored ferns and a pale slit of sky showed. Now each ride layer is
the painting itself scaled so its own rock reaches the screen's right edge, and each skirt piece
is a column of rock ragged on both sides, lapping over the one beside it, so no straight edge is
ever seen. No picture is turned.
"""
import numpy as np

from kr_cut import AIR, array, fold, keyed, leaned, picture, resized, trimmed

MOSS_GREY = (112, 132, 126)


def scaled_cliff(name, scale):
    image = trimmed(resized(keyed(name), scale))
    values = array(image)
    # every near-white speck (painted flowers and barnacles that read as rings) to moss grey
    pale = values[..., :3].min(axis=2) > 170
    values[pale, :3] = MOSS_GREY

    return values


def ragged_foot(values, seed):
    # each column ends at its own row, so the foot laps over the picture below without a line
    height, width = values.shape[:2]
    rng = np.random.default_rng(seed)
    ends = height - 6 - np.convolve(rng.integers(0, 36, width), np.ones(5) / 5, mode='same')
    rows = np.arange(height)[:, None]
    values[..., 3] *= np.clip((ends[None, :] - rows) / 8, 0, 1)

    return values


def ragged_right(values, seed, depth=18):
    # the right side broken into the rock's own silhouette, moonlit along its edge
    height, width = values.shape[:2]
    rng = np.random.default_rng(seed)
    wobble = np.convolve(rng.normal(0, 7, height + 30), np.ones(31) / 31, mode='same')[15:15 + height]
    bumps = np.convolve(rng.integers(0, depth, height), np.ones(9) / 9, mode='same')
    edge = np.clip(width - depth + wobble * 1.6 - bumps * 0.6, width - depth * 2, width - 1).astype(int)
    for y in range(height):
        values[y, edge[y]:, 3] = 0
        lit = slice(max(0, edge[y] - 2), edge[y])
        values[y, lit, :3] += (np.array([176, 206, 204]) - values[y, lit, :3]) * 0.35

    return values


def ragged_left(values, seed, depth=26):
    # the cliff's seaward side broken into boulders (its own painted ferns and ledges stay), and its
    # top corner worn round, so no flat slab, ruled side or square corner shows (round 5, row 11)
    height, width = values.shape[:2]
    rng = np.random.default_rng(seed)
    rows = np.arange(height)
    bulges = np.zeros(height)
    for _ in range(height // 40):
        centre, size = rng.uniform(0, height), rng.uniform(10, 22)
        bulges = np.maximum(bulges, depth * 0.7 * np.clip(1 - np.abs(rows - centre) / size, 0, 1) ** 0.5)
    edge = depth - bulges + np.convolve(rng.integers(-3, 4, height), np.ones(3) / 3, mode='same')
    edge += np.clip(30 - rows, 0, 30) * 0.9
    edge = np.clip(edge, 0, width // 3).astype(int)
    for y in range(height):
        values[y, :edge[y], 3] = 0
        values[y, edge[y]:edge[y] + 2, :3] *= 0.6

    return values


def ride_layer(name, scale, rows, x, seed):
    # a ride layer from x to the screen's right edge: the painting's own rock all the way across
    width = 384 - x
    values = scaled_cliff(name, scale)
    if values.shape[1] < width:
        values = scaled_cliff(name, scale * width / values.shape[1] + 0.005)
    values = values[rows[0]:rows[1], :width]
    if values.shape[1] < width:
        raise ValueError(f'{name} at {scale} is {values.shape[1]} wide, short of {width}')

    image = leaned(picture(ragged_left(ragged_foot(values, seed), seed + 50)), AIR['pier'], 0.08)
    print(name, image.size)

    return fold(image, 48)


def skirt(name, scale, rows, seed, hidden=0):
    # a column of the sea cliff hung under the Hill's first screen, ragged on both sides; its first
    # `hidden` rows left clear where they stood behind the gully's floor as a pale band (round 9,
    # row 8), as everywhere else the Hill's own ground covers them
    values = scaled_cliff(name, scale)[rows[0]:rows[1]]
    values = ragged_right(ragged_foot(values, seed), seed + 1)
    values[:hidden, :, 3] = 0
    image = leaned(picture(values), AIR['pier'], 0.08)
    print('skirt', name, image.size)

    return fold(image, 48)


def cliffs():
    return {
        'shaft-cliff': ride_layer('kr-shaft-cliff', 0.34, (0, 410), 203, 1),
        'shaft-cliff-b': ride_layer('kr-shaft-cliff-b', 0.34, (0, 410), 207, 2),
        'shaft-cliff-c': ride_layer('kr-shaft-cliff', 0.37, (96, 506), 203, 3),
        'dress/skirt-a': skirt('kr-shaft-cliff', 0.34, (20, 430), 4),
        'dress/skirt-b': skirt('kr-shaft-cliff-b', 0.34, (40, 450), 5),
        'dress/skirt-c': skirt('kr-shaft-cliff', 0.37, (60, 470), 6, hidden=16),
    }
