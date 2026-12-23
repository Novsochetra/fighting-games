"""Great fallen stones, each turned the way it came to rest and lit by how it lies: the face that looks up to the left
takes the day, a stone tipped away from it stays dull. They are laid one over the other on a bed (`Bed`)."""
import numpy as np

from bm_kit_matter import noise

DAY = np.array([-0.58, -0.81])


def runs(size, long, seed):
    """A worn edge goes in runs: the same step for a few pixels, then another. From -1 to 1."""
    steps = np.random.default_rng(seed).uniform(-1, 1, size // long + 3)

    return lambda along: steps[np.clip((along // long).astype(int) + 1, 0, len(steps) - 1)]


def outline(across, down, half, chips, worn):
    """How deep inside its own edge each pixel of a stone lies, less than 0 outside it."""
    wide, tall = half
    deep = np.minimum(wide - np.abs(across), tall - np.abs(down)) + worn
    for (side, end), size in zip(((-1, -1), (1, -1), (-1, 1), (1, 1)), chips):
        deep = np.minimum(deep, (wide - side * across + tall - end * down) * 0.7071 - size)

    return deep


def corners(random, size):
    """All four are worn; one of them is broken right off in most of the larger stones."""
    chips = random.uniform(0.6, 2.2, 4)
    if min(size) > 9 and random.random() < 0.7:
        chips[random.integers(0, 4)] = random.uniform(3, max(3.4, min(size) * 0.34))

    return chips


def planes(across, down, half, lean, seed):
    """The steps of its face by how each side of it looks at the day."""
    wide, tall = half
    turn = np.radians(lean)
    upper = np.array([np.sin(turn), -np.cos(turn)]) @ DAY
    left = np.array([-np.cos(turn), -np.sin(turn)]) @ DAY
    along, up = runs(int(wide * 2), 5, seed), runs(int(tall * 2), 4, seed + 1)
    top, near, foot, far = down + tall, across + wide, tall - down, wide - across
    out = np.full(across.shape, 3.0)
    mottled = noise((64, 64), (13, 6), seed)[np.clip(down + 30, 0, 63).astype(int), np.clip(across + 30, 0, 63).astype(int)]
    out += np.where(mottled > 0.3, 0.7, np.where(mottled < -0.5, -0.6, 0))
    out -= np.where((foot < tall * 0.62 + up(across + wide) * 2.4) | (far < wide * 0.22 + up(down + tall) * 2), 0.9, 0)
    out -= np.where((foot < 2.4 + along(across + wide)) | (far < 1.8), 0.9, 0)
    thick = np.clip(tall / 5, 1.6, 3.4)
    out = np.where((near < thick * 0.7 + up(down + tall)) & (foot > 2), np.interp(left, (0.35, 0.55, 0.8), (2.8, 3.8, 5)), out)
    ledge = top < thick + along(across + wide) * 1.3
    out = np.where(ledge & (far > 1.4), np.interp(upper, (0.55, 0.75, 0.9), (4, 5, 5.7)), out)
    shine = (top < thick * 0.5 + along(across + wide + 3)) & (far > 2.2)

    return np.where(shine, np.interp(upper, (0.55, 0.75, 0.9), (4.8, 6, 6.8)), out)


def cracked(out, across, down, half, seed):
    random = np.random.default_rng(seed)
    x, long = random.uniform(-0.4, 0.5) * half[0], half[1] * random.uniform(0.9, 1.7)
    bend = runs(int(half[1] * 2), 3, seed)
    away = across - x - bend(down + half[1]) * 1.6 - (down + half[1]) * 0.24
    deep = down + half[1] < long
    out = np.where(deep & (np.abs(away) < 0.55), 0.3, out)

    return np.where(deep & (np.abs(away - 1) < 0.5), np.minimum(out + 1.2, 5.4), out)


def moulded(out, across, down, half, seed):
    """Two grooves of a carved band along it, worn off at one end."""
    end = half[0] * np.random.default_rng(seed).uniform(0.3, 0.8)
    for row in (0.36, 0.62):
        away = down + half[1] - max(4.5, half[1] * 2 * row)
        worn = across < end
        out = np.where(worn & (np.abs(away) < 0.55), 1, np.where(worn & (np.abs(away - 1) < 0.5), 5, out))

    return out


def drilled(out, across, down, half, seed):
    """The holes its masons lifted it by: one, or in a long stone three, no two as far apart, for two level ones are eyes."""
    first = np.random.default_rng(seed).uniform(-0.6, -0.3) * half[0]
    row = -half[1] * 0.1
    places = ((first, row), (first + 6, row + 1), (first + half[0] * 1.05, row - 1)) if half[0] > 11 else ((first, row),)
    for x, y in places:
        out = np.where(np.maximum(np.abs(across - x), np.abs(down - y)) < 1.1, 0.2, out)

    return out


MARKS = {'crack': cracked, 'band': moulded, 'holes': drilled}


def stone(bed, x, y, wide, tall, lean=0.0, seed=0, mark='', mat='stone', lift=0.0, deep=3, worn=0.8):
    """One stone, its middle at (x, y); `lean` in degrees, its right end the lower one where it is over 0."""
    random = np.random.default_rng(seed)
    column, row = bed.grid()
    turn, half = np.radians(lean), (wide / 2, tall / 2)
    dx, dy = column + 0.5 - x, row + 0.5 - y
    across, down = dx * np.cos(turn) + dy * np.sin(turn), dy * np.cos(turn) - dx * np.sin(turn)
    rough = runs(wide, 4, seed + 7)(across + half[0]) * worn * 0.5 + runs(tall, 4, seed + 8)(down + half[1]) * worn * 0.5
    inside = outline(across, down, half, corners(random, (wide, tall)), rough)
    face = planes(across, down, half, lean, seed)
    for name in mark.split():
        face = MARKS[name](face, across, down, half, seed + 3)

    # its joint, but for the edge that looks up: there the stone behind it is the dark
    joint = (inside < 1) & ~((down + half[1] < 1.6) & (inside > 0))
    solid = inside > 0
    bed.shaded(solid, deep)
    bed.put(solid, np.where(joint, 0.2, np.maximum(face + lift, 0.6)), mat)

    return bed
