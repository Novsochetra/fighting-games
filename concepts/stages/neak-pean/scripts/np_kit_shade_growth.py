"""What grows and runs on the shaded kits: moss that creeps out of joints, ferns, creepers, thin roots,
flowstone and its drops. Each draws tones on a sheet that wraps sideways."""
import numpy as np

from np_kit_shade_matter import noise


def cushion(out, spot, half, drop, random):
    """Moss lying over an edge at `spot` (x, the edge's row): domed over it, hanging in uneven lobes
    under it, light where it bulges and dark at its hem."""
    x, y = spot
    height, width = out.shape
    lobes = random.uniform(0, 2 * np.pi, 2)
    for column in range(-half, half + 1):
        near = 1 - (abs(column) / (half + 1)) ** 2
        hang = near * drop * (0.75 + 0.35 * np.sin(column * 1.3 + lobes[0])) + random.choice((0, 0, 1))
        top, foot = y - int(near > 0.55), y + max(1, round(hang))
        for row in range(max(0, top), min(height, foot + 1)):
            share = (row - top) / max(1, foot - top)
            tone = 4.2 - share * 2.6 - 0.8 * column / (half + 1) + random.normal(0, 0.3)
            out[row, (x + column) % width] = 0.9 if row == foot else tone


def frond(out, root, turn, long, random, tone=3.6):
    """One frond of a fern: a stem that bends down as it goes, leaflets either side, longest near a
    third of the way and gone at the tip."""
    height, width = out.shape
    x, y = root
    slope = turn
    for step in range(long):
        share = step / long
        size = int(round(2.6 * np.sin(np.pi * min(1, share * 1.15 + 0.12))))
        for side in (-1, 1):
            for reach in range(1, size + 1):
                row, column = round(y + side * reach * abs(np.cos(slope)) + reach * 0.4), round(x - side * reach * np.sin(slope))
                if 0 <= row < height and (step + reach) % 2 == 0:
                    out[row, column % width] = tone - (0.9 if side > 0 else 0) - share * 0.6 + random.normal(0, 0.25)

        if 0 <= round(y) < height:
            out[round(y), round(x) % width] = tone + 0.9 - share * 1.2

        x, y = x + np.cos(slope), y + np.sin(slope)
        slope += (np.pi / 2 - slope) * 0.09


def fern(out, root, size, random, up=False):
    """Fronds from one root: arching out and hanging down, or up out of a joint and over."""
    turns = np.linspace(-0.15, np.pi + 0.15, 6) if not up else np.linspace(-0.35 * np.pi, -0.65 * np.pi, 4)
    for i in random.permutation(len(turns)):
        middle = abs(i - (len(turns) - 1) / 2) / (len(turns) / 2)
        long = int(size * random.uniform(0.75, 1.05) * (1 - 0.25 * middle))
        frond(out, root, turns[i] + random.uniform(-0.15, 0.15), long, random, 2.6 + 1.2 * (i % 2))


# a leaf of a creeper as it hangs off its stem: (down, out, how light)
LEAF = ((0, 1, 0.9), (0, 2, 0.4), (1, 1, 0.1), (1, 2, 0.7), (1, 3, -0.3), (2, 2, -0.9))


def creeper(out, x, long, random, top=1):
    """A stem that sways, a hanging leaf to one side and then the other, smaller toward the tip."""
    height, width = out.shape
    sway, turn = random.uniform(0.5, 1.4), random.uniform(0, 6)
    side, wait = random.choice((-1, 1)), 0
    for y in range(top, min(top + long, height)):
        column = round(x + sway * np.sin(y * 0.24 + turn))
        if np.isnan(out[y, column % width]) or out[y, column % width] < 1.6:
            out[y, column % width] = 1.5

        wait -= 1
        share = (y - top) / long
        if wait > 0 or share > 0.94:
            continue

        for down, away, light in LEAF[:6 if share < 0.6 else 4 if share < 0.85 else 2]:
            if y + down < height:
                out[y + down, (column + side * away) % width] = 3.5 + light - share * 1.1 + 0.4 * (side < 0)

        side, wait = -side, int(random.integers(2, 5))


def thread(out, x, rows, random, tone=3.2):
    """A root wandering down over `rows`, two pixels wide where it is oldest, forked once if long."""
    first, last = rows
    height, width = out.shape
    fork, thick = first + (last - first) * random.uniform(0.35, 0.6), first + (last - first) * random.uniform(0.2, 0.55)
    branch, lean, drift = x, random.choice((-1, 1)), random.uniform(-0.18, 0.18)
    for y in range(first, min(last, height)):
        x += drift + random.choice((-0.5, 0, 0, 0.5))
        if y < thick:
            out[y, (round(x) + 1) % width] = tone - 1.6

        share = (y - first) / max(1, last - first)
        out[y, round(x) % width] = tone - share * 1.3
        if last - first > 11 and y > fork and share < 0.86:
            branch += lean * random.choice((0, 0.5, 0.5, 1))
            out[y, round(branch) % width] = tone - 0.8 - share * 1.1
        else:
            branch = x


def drip(out, x, long, random, wide=1.9):
    """A stalactite out of the joints: a pixel or two at its tip, lit down its left, banded where it
    grew, a shorter one or two close beside it."""
    height, width = out.shape
    others = [(x + side * random.uniform(3, 5.5), long * random.uniform(0.35, 0.7), wide * 0.75) for side in (-1, 1)]
    for middle, reach, half in [*others[:int(random.integers(1, 3))], (x, long, wide)]:
        for y in range(min(int(reach), height)):
            share = y / reach
            now = half * (1 - share) ** 0.75 + 0.35
            for column in range(int(np.floor(middle - now)), int(np.ceil(middle + now)) + 1):
                across = (column + 0.5 - middle) / now
                if abs(across) <= 1:
                    out[y, column % width] = 3.1 - across * 1.5 - share * 0.9 + 0.45 * np.sin(y * 1.1 + x)


def tuft(out, x, foot, spec, random):
    """Blades of grass fanned from one root on the row `foot`."""
    height, width = out.shape
    count, tall = spec
    for i in range(count):
        side = (i / max(1, count - 1) - 0.5) * 2
        high = max(2, round(tall * random.uniform(0.7, 1.05) * (1 - 0.4 * abs(side))))
        for step in range(high):
            share = step / max(1, high - 1)
            column = round(x + side * 1.4 + side * share ** 1.6 * high * 0.5)
            out[foot - step, column % width] = 1.4 + (2.8 + 0.7 * (i % 2)) * share


def waterline(tones, stones, line, seed):
    """Algae where water stands against a wall, in tones of moss: thick in the joints near row `line`,
    creeping up some stones and not others, thin a stone's height away from it. The wall's own light
    and joints carry on through it."""
    size = tones.shape[::-1]
    rows = np.arange(size[1])[:, None]
    near = 1 - np.abs(rows - line) / np.where(rows < line, 26, 16)
    own = np.random.default_rng(seed).normal(0, 0.24, stones['count'])[stones['stone']]
    patch = noise(size, (22, 9), seed) * 0.35 + noise(size, (3, 2), seed + 1) * 0.26
    much = near + own + patch
    grows = (much > 0.66) | ((stones['deep'] < 1.3) & (much > 0.25))

    return np.where(grows, 0.62 * tones - 0.1 + noise(size, (3, 2), seed + 2) * 0.55 - 0.4 * own, np.nan)
