"""What grows on the shaded kits' stones, in tones of its own ramp (0 its darkest): moss lying on ledges
and hanging over edges, crusts of lichen, ferns, creepers, beards and tufts."""
import numpy as np

from bc_kit_shade_matter import noise

UP = np.array([0.0, -1.0])


def ledge_moss(pile_, seed, much=0.35, drop=(1.5, 4.0), lattice=(46, 34)):
    """Moss on the upper edges of stones, thick in some stretches of the wall and none in others: light
    where it bulges, uneven at its hem, spilling into the joint over it."""
    size, deep = pile_['size'], pile_['deep']
    where = noise(size, lattice, seed) + 0.5 * noise(size, (11, 9), seed + 1)
    ragged = noise(size, (3.4, 60), seed + 2) * 0.6 + noise(size, (7, 30), seed + 3) * 0.5
    grows = where > 1 - 2 * much
    hang = np.where(grows, drop[0] + (drop[1] - drop[0]) * np.clip(ragged + 0.5, 0, 1), 0)
    up = pile_['faces'] @ UP > 0.55
    on = up & (deep > 0) & (deep < hang)
    joint = grows & (deep <= 0) & (np.roll(on, -1, 0) | np.roll(on, -2, 0))
    tones = 4.4 - deep / np.maximum(hang, 1) * 2.8 + noise(size, (3, 2), seed + 4) * 0.7

    return np.where(on, tones, np.where(joint, 2.0, np.nan))


def crusts(size, seed, spots, reach=(1.0, 2.6)):
    """Lichen: `spots` patches, each a few round crusts that touch, lit on their upper left."""
    width, height = size
    random = np.random.default_rng(seed)
    out = np.full((height, width), np.nan)
    for _ in range(spots):
        x, y = random.uniform((0, 0), (width, height))
        for _ in range(int(random.integers(2, 7))):
            across, down, radius = x + random.normal(0, 3.4), y + random.normal(0, 2.4), random.uniform(*reach)
            rows, columns = np.mgrid[int(down) - 4:int(down) + 5, int(across) - 4:int(across) + 5]
            dx, dy = columns + 0.5 - across, rows + 0.5 - down
            on = np.hypot(dx, dy * 1.2) < radius
            tone = 1.6 - (dx + dy) / radius * 0.8 + random.normal(0, 0.3)
            out[(rows % height)[on], (columns % width)[on]] = tone[on]

    return out


def on_faces(crust, pile_, share, seed):
    """Keeps lichen to the faces of some of the stones, a pixel clear of their joints."""
    random = np.random.default_rng(seed)
    wears = np.append(random.random(len(pile_['stones'])) < share, False)[pile_['owner']]

    return np.where(wears & (pile_['deep'] > 1), crust, np.nan)


def cushion(out, spot, half, drop, random):
    """Moss lying over an edge at `spot`: domed over it, hanging in uneven lobes under it."""
    x, y = spot
    lobes = random.uniform(0, 2 * np.pi)
    for column in range(-half, half + 1):
        near = 1 - (abs(column) / (half + 1)) ** 2
        hang = near * drop * (0.75 + 0.35 * np.sin(column * 1.3 + lobes)) + random.choice((0, 0, 1))
        top, foot = y - int(near > 0.55), y + max(1, round(hang))
        for row in range(top, foot + 1):
            share = (row - top) / max(1, foot - top)
            out[row, (x + column) % out.shape[1]] = 0.9 if row == foot else 4.6 - share * 2.7 - 0.8 * column / (half + 1) + random.normal(0, 0.3)


def frond(out, root, turn, long, random, tone):
    """One frond of a fern: a stem that bends down as it goes, leaflets either side, gone at its tip."""
    height, width = out.shape
    (x, y), slope = root, turn
    for step in range(long):
        share = step / long
        size = int(round(2.7 * np.sin(np.pi * min(1, share * 1.15 + 0.12))))
        for side in (-1, 1):
            for reach in range(1, size + 1):
                row, column = round(y + side * reach * abs(np.cos(slope)) + reach * 0.4), round(x - side * reach * np.sin(slope))
                if 0 <= row < height and (step + reach) % 2 == 0:
                    out[row, column % width] = tone - (1.0 if side > 0 else 0) - share * 0.6 + random.normal(0, 0.2)
        if 0 <= round(y) < height:
            out[round(y), round(x) % width] = tone + 1.0 - share * 1.2
        x, y = x + np.cos(slope), y + np.sin(slope)
        slope += (np.pi / 2 - slope) * 0.09


def fern(out, root, size, random, up=False):
    """Fronds from one root: arching out and hanging down, or up out of a joint and over."""
    turns = np.linspace(-0.4 * np.pi, -0.6 * np.pi, 4) if up else np.linspace(-0.15, np.pi + 0.15, 6)
    for i in random.permutation(len(turns)):
        middle = abs(i - (len(turns) - 1) / 2) / (len(turns) / 2)
        long = int(size * random.uniform(0.75, 1.05) * (1 - 0.25 * middle))
        frond(out, root, turns[i] + random.uniform(-0.15, 0.15), long, random, 2.4 + 1.3 * (i % 2))


# a leaf of a creeper as it hangs off its stem: (down, out, how light)
LEAF = ((0, 1, 0.9), (0, 2, 0.4), (1, 1, 0.1), (1, 2, 0.7), (1, 3, -0.3), (2, 2, -0.9))


def creeper(out, x, rows, random, tone=3.4):
    """A stem that sways, a leaf to one side and then the other, smaller toward the tip."""
    height, width = out.shape
    first, last = rows
    sway, turn = random.uniform(0.5, 1.4), random.uniform(0, 6)
    side, wait = random.choice((-1, 1)), 0
    for y in range(first, min(last, height)):
        column, share = round(x + sway * np.sin(y * 0.24 + turn)), (y - first) / max(1, last - first)
        out[y, column % width] = np.fmax(out[y, column % width], tone - 2)
        wait -= 1
        if wait > 0 or share > 0.94:
            continue
        for down, away, light in LEAF[:6 if share < 0.6 else 4 if share < 0.85 else 2]:
            if y + down < height:
                out[y + down, (column + side * away) % width] = tone + light - share * 1.1 + 0.4 * (side < 0)
        side, wait = -side, int(random.integers(2, 5))


def beard(out, x, half, rows, random, tone=3.6):
    """A beard of moss: locks side by side that overlap, the longest near its middle, each two to four
    wide, light down its left and at its root, dark between it and the next, thin and torn at its tip."""
    height, width = out.shape
    first, last = rows
    left = -half
    while left <= half:
        wide = int(random.integers(2, 5))
        off = min(1, abs(left + wide / 2) / (half + 1))
        long = max(3, (last - first) * max(0.12, 1 - off ** 1.4) * random.uniform(0.55, 1.05))
        sway, sinks = random.uniform(-1.2, 1.2), int(3.4 * off ** 2 + random.integers(0, 2))
        for step in range(sinks, int(long)):
            share = step / long
            now = wide if share < 0.55 else max(1, round(wide * (1 - share) * 2))
            row, start = first + step, x + left + round(sway * share ** 2 * 2) + (wide - now) // 2
            if row >= height or (share > 0.8 and random.random() < 0.25):
                continue
            for column in range(now):
                shade = 0.7 if column == 0 else -1.1 if column == now - 1 and now > 1 else 0
                clump = 0.5 * np.sin((step + left * 3) * 0.9)
                out[row, (start + column) % width] = tone + shade + clump - share * 1.9 - off * 0.7
        left += wide - int(random.random() < 0.3)


def tuft(out, x, foot, spec, random, tone=1.4):
    """Blades fanned from one root on the row `foot`."""
    width, (count, tall) = out.shape[1], spec
    for i in range(count):
        side = (i / max(1, count - 1) - 0.5) * 2
        high = max(2, round(tall * random.uniform(0.7, 1.05) * (1 - 0.4 * abs(side))))
        for step in range(high):
            share = step / max(1, high - 1)
            out[foot - step, round(x + side * 1.4 + side * share ** 1.6 * high * 0.5) % width] = tone + (2.8 + 0.7 * (i % 2)) * share
