"""What a thousand years leave on cut sandstone: lichen in rosettes, dark streaks under the joints, beds
that weathered out in lines, broken corners, and the round holes its bearers' pegs once stood in."""
import numpy as np

from bc_kit_light import depths
from bc_kit_tones import around, noise


def boxes_of(labels):
    """Every stone that does not cross the sheet's edge, as (number, left, top, right, bottom)."""
    rows, columns = np.indices(labels.shape)
    count = labels.max() + 1
    out = []
    low, high = np.full((count, 2), 10 ** 6), np.full((count, 2), -1)
    for axis, place in enumerate((columns, rows)):
        np.minimum.at(low[:, axis], labels.ravel(), place.ravel())
        np.maximum.at(high[:, axis], labels.ravel(), place.ravel())
    for one in range(1, count):
        if high[one, 0] - low[one, 0] < 90 and high[one, 1] - low[one, 1] < 90 and high[one, 0] > 0:
            out.append((one, *low[one], *high[one]))

    return out


def broken_corners(labels, share, seed):
    """A share of the stones without one of their corners: it goes to the joint, on a rough slant."""
    random = np.random.default_rng(seed)
    rows, columns = np.indices(labels.shape)
    out = labels.copy()
    for one, left, top, right, bottom in boxes_of(labels):
        if random.random() > share or right - left < 12:
            continue

        size, hand, foot = random.uniform(3, 6.5), random.random() < 0.5, random.random() < 0.35
        across = (columns - left) if hand else (right - columns)
        down = (bottom - rows) if foot else (rows - top)
        out[(labels == one) & (across + down * random.uniform(0.8, 1.6) + noise(labels.shape[::-1], (3, 3), one) < size)] = 0

    return out


def pegged(tones, labels, share, seed):
    """Round holes in pairs on the larger stones, dark, the lower right of each lip lit."""
    random = np.random.default_rng(seed)
    out = tones.copy()
    for one, left, top, right, bottom in boxes_of(labels):
        wide, tall = right - left, bottom - top
        if random.random() > share or wide < 19 or tall < 12:
            continue

        y = top + tall // 2 - int(random.integers(0, 3))
        for x in (left + round(wide * 0.3), left + round(wide * 0.7)):
            if (labels[y - 1:y + 4, x - 1:x + 4] == one).all():
                out[y:y + 2, x:x + 2] = 1.4
                out[y, x + 1] = 2.2
                out[y + 2, x:x + 2] += 1.3
                out[y:y + 2, x + 2] += 0.9

    return out


def bedded(tones, labels, share, seed):
    """Some stones wear away along their beds: broken level lines, each dark with light under it."""
    random = np.random.default_rng(seed)
    height = len(tones)
    chosen = random.random(labels.max() + 1) < share
    inside = (depths(labels, 3) >= 3) & chosen[labels]
    out = tones.copy()
    broken = noise(labels.shape[::-1], (8, 2), seed + 1)
    step = random.integers(3, 6, labels.max() + 1)[labels]
    rows = np.arange(height)[:, None]
    line = inside & (rows % step == 0) & (broken > -0.1)
    out[line] -= 1.3
    under = np.roll(line, 1, 0) & inside
    out[under] += 0.7

    return out


def streaked(tones, labels, count, seed):
    """Dark water stains that start under a joint and run down over whatever stands below."""
    random = np.random.default_rng(seed)
    height, width = tones.shape
    out = tones.copy()
    under = np.argwhere((np.roll(labels, 1, 0) == 0) & (labels > 0))
    for row, column in under[random.permutation(len(under))[:count]]:
        long, wide = int(random.integers(9, 34)), int(random.integers(1, 5))
        for across in range(wide):
            mine = long * random.uniform(0.5, 1)
            for step in range(int(mine)):
                y, x = (row + step) % height, (column + across) % width
                if random.random() > step / mine * 0.35:
                    out[y, x] -= 1.0 - 0.55 * step / mine

    return out


def lichens(size, spec, seed):
    """Rosettes in loose groups, as tones: open in the middle when old, ragged, lit on the upper left."""
    width, height = size
    random = np.random.default_rng(seed)
    y, x = np.mgrid[0:height, 0:width]
    ragged = noise(size, (2.6, 2.6), seed + 1) * 1.3 + noise(size, (6, 6), seed + 2)
    out = np.full((height, width), np.nan)
    for _ in range(spec['groups']):
        middle = random.uniform(0, width), random.uniform(*spec['rows'])
        for _ in range(int(random.integers(*spec['many']))):
            cx, cy = middle[0] + random.normal(0, spec['spread']), middle[1] + random.normal(0, spec['spread'] * 0.6)
            radius = random.uniform(*spec['radius'])
            across, down = (x - cx + width / 2) % width - width / 2, y - cy
            away = np.hypot(across, down * 1.2) + ragged
            ring = away < radius
            out = np.where(ring, spec['tone'] + (away > radius - 1.6) * 0.9 - (across + down) / radius * 0.8, out)
            if radius > 4.4:
                out = np.where(away < radius * 0.35, np.nan, out)

    solid = ~np.isnan(out)
    out[solid & (around(solid).sum(0) < 3)] = np.nan

    return out
