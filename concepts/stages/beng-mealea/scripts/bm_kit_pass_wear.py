"""What six hundred years of rain do to a wall: cracks, knocked-off corners, wet streaks that run down
over stone after stone, and moss where a low corner stays damp."""
import numpy as np

from bm_kit_matter import noise
from bm_kit_pass_bond import OPEN
from bm_kit_pass_faces import beside


def corners_off(labels, share, seed):
    """Corners knocked off the stones, two to five pixels of each, always aslant."""
    height, width = labels.shape
    random = np.random.default_rng(seed)
    out = labels.copy()
    up, left = beside(labels, -1, 0) != labels, beside(labels, 0, -1) != labels
    down, right = beside(labels, 1, 0) != labels, beside(labels, 0, 1) != labels
    for edge, side, onward, inward in ((up, left, 1, 1), (up, right, 1, -1), (down, right, -1, -1), (down, left, -1, 1)):
        spots = np.argwhere(edge & side)
        for y, x in spots[random.random(len(spots)) < share]:
            deep, long = int(random.integers(2, 5)), int(random.integers(2, 6))
            for i in range(deep):
                reach = round(long * (1 - i / deep))
                columns = (x + inward * np.arange(reach)) % width
                row = (y + onward * i) % height
                out[row, columns] = np.where(labels[row, columns] == labels[y, x], OPEN, out[row, columns])

    return out


def cracks(tones, labels, spots, seed):
    """`spots` are (x, y, how long, how it leans): a dark line that breaks its way down and takes a joint
    with it, a thin light on its right lip."""
    height, width = labels.shape
    random = np.random.default_rng(seed)
    out = tones.copy()
    for x, y, long, lean in spots:
        at, step = float(x), 0
        for i in range(long):
            row, column = (y + i) % height, round(at) % width
            if labels[row, column] != OPEN:
                out[row, column] = 0.7
                out[row, (column + 1) % width] += 0.8

            if step == 0:
                step = int(random.integers(1, 4))
                at += random.choice((-1, 1, 1)) * np.sign(lean) if random.random() < abs(lean) else random.choice((-1, 0, 1))

            step -= 1

    return out


def streaks(tones, spots, seed):
    """Wet dark water marks: `spots` are (x, its first row, how long, how wide). Each is a few runs side
    by side, longest in the middle, a step darker than the stone and hard at its edge, and where the water
    still runs a thread of it takes the light."""
    height, width = tones.shape
    random = np.random.default_rng(seed)
    out = tones.copy()
    wet = np.zeros(tones.shape, bool)
    for x, top, long, wide in spots:
        runs = random.uniform(0.35, 1, wide) * (1 - np.abs(np.linspace(-0.8, 0.8, wide)) ** 2)
        runs = np.maximum(runs, np.roll(runs, 1) * 0.86)
        for i, run in enumerate(runs):
            rows = np.arange(top, top + max(2, round(run * long))) % height
            drift = (rows - top) // 17 % 2
            wet[rows, (x + i + drift) % width] = True

    out[wet] -= 1.0
    edge = wet & ~np.roll(wet, 1, 1)
    out[edge] -= 0.35
    for x, top, long, wide in spots:
        thread = x + wide // 2 + int(random.integers(-1, 2))
        for first, count in ((2, int(random.integers(3, 6))), (int(long * 0.45), int(random.integers(2, 5)))):
            out[(top + first + np.arange(count)) % height, thread % width] = 5

    return out, wet


def moss(labels, spots, seed):
    """Moss: `spots` are (x, y, how wide, how far it hangs). Each holds on to the bed nearest to it, thick
    at one end and thin at the other, and hangs over the stone below in uneven locks, light on top."""
    height, width = labels.shape
    random = np.random.default_rng(seed)
    joints = beside(labels, 1, 0) != labels
    out = np.full(labels.shape, np.nan)
    for x, y, wide, hangs in spots:
        beds = [abs(row - y) + 99 * (not joints[row % height, x % width]) for row in range(y - 14, y + 14)]
        bed = y - 14 + int(np.argmin(beds))
        for first, long, lock in locks_of(wide, hangs, random):
            for i in range(long):
                top = bed - int(lock > hangs * 0.5 and 0 < i < long - 1)
                foot = bed + max(0, lock - (i in (0, long - 1)) * int(random.integers(1, 3)))
                rows = np.arange(top, foot + 1)
                tone = np.interp(rows, (top, top + 1.5, foot + 1), (3.7 if i else 4.2, 2.8, 0.9))
                out[rows % height, (x + first + i) % width] = tone

    return out


def locks_of(wide, hangs, random):
    """Locks of two to four pixels side by side, a gap now and then: (first column, how wide, how long)."""
    out, x, turn = [], 0, random.random() < 0.5
    while x < wide:
        long, at = int(random.integers(2, 5)), x / wide
        thick = 1 - at if turn else at
        if random.random() > 0.12 + 0.3 * (1 - thick):
            out.append((x, long, round(hangs * (0.15 + 0.85 * thick) * random.uniform(0.35, 1))))

        x += long

    return out


def patch_of(labels, spots):
    """The stones that lie together round each spot (x, y, how far): another load of stone, or a damp
    corner, never one stone here and one there."""
    height, width = labels.shape
    names = np.unique(labels[labels >= 0])
    rows, columns = np.indices(labels.shape)
    mine = set()
    for x, y, far in spots:
        across = np.abs((columns - x + width / 2) % width - width / 2)
        down = np.abs((rows - y + height / 2) % height - height / 2)
        inside = np.hypot(across, down * 1.5) < far
        counts = {name: (inside & (labels == name)).sum() for name in np.unique(labels[inside]) if name != OPEN}
        mine |= {name for name, count in counts.items() if count > 0.55 * (labels == name).sum()}

    return np.isin(labels, [name for name in names if name in mine])


def blotted(labels, seed):
    """Where the green of the damp has come through: most of a stone, never cut off square at its joint."""
    height, width = labels.shape

    return noise((width, height), (16, 13), seed) + noise((width, height), (5, 4), seed + 1) * 0.5 > -0.2
