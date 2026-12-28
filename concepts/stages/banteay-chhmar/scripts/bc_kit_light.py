"""Light on stones: each one a mass that rises from its joints, lit from high on the upper left. Tones
fall in clean planes (a lit cap, a face, a shaded foot) and not in grain, as a painter sets them."""
import numpy as np

from bc_kit_tones import around, noise

LIGHT = (0.5, 0.86)


def depths(labels, reach):
    """How many pixels in from its own edge each pixel of a stone lies, 1 at the edge, up to `reach`."""
    alive = labels > 0
    depth = alive.astype(int)
    for step in range(1, reach):
        near = around(np.where(alive, labels, 0), step % 2)
        alive = alive & (near == labels).all(0)
        depth += alive

    return depth


def places(labels):
    """Where each pixel lies in its stone, down and across, from -1 to 1, round the picture's edge."""
    height, width = labels.shape
    count = labels.max() + 1
    out = []
    for axis, size in ((0, height), (1, width)):
        turn = np.arange(size) * 2 * np.pi / size
        turn = np.broadcast_to(turn[:, None] if axis == 0 else turn[None], labels.shape)
        flat = labels.ravel()
        middle = np.arctan2(np.bincount(flat, np.sin(turn).ravel(), count), np.bincount(flat, np.cos(turn).ravel(), count))
        far = (turn - middle[labels] + np.pi) % (2 * np.pi) - np.pi
        most = np.ones(count) * 1e-6
        np.maximum.at(most, flat, np.abs(far).ravel())
        out.append(far / most[labels])

    return out


def slopes(depth, reach):
    """How far each pixel turns to the light, about -1 to 1."""
    tall = np.sqrt(np.minimum(depth, reach) / reach)
    tall = (tall * 2 + around(tall, 0).sum(0)) / 6
    across = np.roll(tall, -1, 1) - np.roll(tall, 1, 1)
    down = np.roll(tall, -1, 0) - np.roll(tall, 1, 0)

    return across * LIGHT[0] + down * LIGHT[1]


def lit(labels, spec, seed):
    """The tones of the stones. `spec`: `body` the ramp's middle, `own` how far stones differ, `broad`
    how far whole stretches do, `round` how strong the light is, `fall` how much a stone darkens down
    its height, `edge` its bright rim, `foot` the tone of its shaded rim, `joint` that of the gaps.
    `quiet` is how much of the light whole stretches lose, so the eye finds calm places in a wall."""
    size = labels.shape[::-1]
    random = np.random.default_rng(seed)
    count = labels.max() + 1
    reach = spec.get('reach', 4)
    depth = depths(labels, reach + 1)
    down, across = places(labels)
    slope = slopes(depth, reach)

    own = np.clip(random.normal(0, spec['own'], count), -2.2 * spec['own'], 2.2 * spec['own'])[labels]
    broad = noise(size, spec.get('patch', (60, 44)), seed + 3) * spec['broad']
    worn = noise(size, spec.get('grain', (3.4, 2.6)), seed + 4) * spec['rough']
    bold = 1 - spec.get('quiet', 0) * (0.5 + 0.5 * np.clip(noise(size, spec.get('calm', (74, 46)), seed + 6) * 1.7, -1, 1))
    fall = (down * 0.8 + across * 0.45) * spec['fall'] * bold
    tones = spec['body'] + own * bold + broad + worn + slope * spec['round'] * bold - fall

    rim = depth == 1
    tones = np.where(rim & (slope > 0.2), np.maximum(tones, spec['body'] + own * bold) + spec['edge'] * bold, tones)
    foot = spec['foot'] + own * 0.4 + (1 - bold) * 0.8
    tones = np.where(rim & (slope < -0.16), np.minimum(tones - 0.8 * bold, foot), tones)

    # the gap right under a stone is the deepest
    under = (labels == 0) & (np.roll(labels, 1, 0) > 0)
    joint = spec['joint'] + 0.45 * (noise(size, (5, 4), seed + 5) > 0.1) - 0.6 * under + (1 - bold) * 0.7

    return np.where(labels > 0, np.maximum(tones, 0.6), np.maximum(joint, 0))


def pitted(tones, labels, count, seed):
    """Laterite's small holes: a dark pixel or two, the lower lip of each catching the light."""
    random = np.random.default_rng(seed)
    height, width = tones.shape
    inside = depths(labels, 3) >= 3
    out = tones.copy()
    ys, xs = np.nonzero(inside)
    for pick in random.permutation(len(ys))[:count]:
        y, x, wide = ys[pick], xs[pick], int(random.integers(1, 3))
        for column in range(x, x + wide):
            out[y, column % width] -= 1.6
            out[(y + 1) % height, column % width] += 0.7

    return out


def cracked(tones, labels, share, seed):
    """A share of the stones split by a thin line that wanders in from an edge, lit on its right."""
    random = np.random.default_rng(seed)
    height, width = labels.shape
    out = tones.copy()
    rim = depths(labels, 2) == 1
    for one in range(1, labels.max() + 1):
        spots = np.argwhere((labels == one) & rim)
        if len(spots) < 24 or random.random() > share:
            continue

        y, x = spots[random.integers(0, len(spots))]
        middle = np.argwhere(labels == one)[len(np.argwhere(labels == one)) // 2]
        turn = np.arctan2(middle[0] - y, middle[1] - x) + random.uniform(-0.5, 0.5)
        fy, fx = float(y), float(x)
        for _ in range(int(random.integers(5, 13))):
            row, column = round(fy) % height, round(fx) % width
            if labels[row, column] != one:
                break
            out[row, column] = 1.2
            out[row, (column + 1) % width] += 0.6
            turn += random.normal(0, 0.45)
            fy, fx = fy + np.sin(turn), fx + np.cos(turn)

    return out
