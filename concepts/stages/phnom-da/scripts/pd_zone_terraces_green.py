"""What grows on the Brick Terraces' stone, no two marks alike: moss along the kerbs in four habits, with
bare slabs between, and creepers of four shapes that hang from them and stir."""
import numpy as np
from PIL import Image

from pd_kit_matter import noise
from pd_kit_terrace import MOSS, top

FRAMES = 4


def slabs():
    """The kit's own paving with nothing grown on it: 16 rows over the walk line, 16 under."""
    return top(64, 81)


# moss on a kerb: each habit gives how far it hangs under the walk line, column by column


def flat(random):
    """Creeps along the slab's edge and hardly hangs."""
    wide = int(random.integers(13, 22))

    return [1 + int(random.random() < 0.45) + 2 * int(random.random() < 0.14) for _ in range(wide)]


def drip(random):
    """A narrow tongue where water comes over."""
    long = int(random.integers(9, 14))

    return [2, 4 + long // 3, long, long - 2, 3 + long // 4, 2, 1][: int(random.integers(5, 8))]


def cushion(random):
    """A round pad, higher than the slab and cut off short."""
    return [2, 3, 4, 4, 5, 4, 3][: int(random.integers(5, 8))]


def locks(random):
    """Two or three locks of their own lengths with stone between them."""
    out = []
    for _ in range(int(random.integers(2, 4))):
        long = int(random.integers(3, 8))
        out += [long // 2, long, max(long - 2, 1)] + [1, 0, 1][: int(random.integers(1, 4))]

    return out


HABITS = (flat, drip, cushion, locks, flat)


def kerb_moss(wall, seed):
    """Moss along a wall's walk line, a slab or two of bare stone after each."""
    random = np.random.default_rng(seed)
    x, habit = int(random.integers(4, 20)), int(random.integers(0, len(HABITS)))
    while x < wall.width - 24:
        lengths = HABITS[habit](random)
        level = wall.walk[x:x + len(lengths)]
        if len(set(level.tolist())) == 1 and not wall.stairs[:, x:x + len(lengths)].any():
            grow(wall, x, lengths, random, HABITS[habit] is cushion)
        x += len(lengths) + int(random.integers(18, 40))
        habit = (habit + int(random.integers(1, 4))) % len(HABITS)


def grow(wall, left, lengths, random, raised):
    for step, long in enumerate(lengths):
        column = left + step
        walk = 184 - int(wall.walk[column]) - wall.top
        first = walk - int(raised and 1 <= step < len(lengths) - 1)
        for row in range(first, walk + long):
            tone = 4.5 - (row - first) * 3.4 / max(long, 4) + random.normal(0, 0.35)
            wall.rgb[row, column] = MOSS[int(np.clip(round(tone), 0, 5))]
            wall.solid[row, column] = True
        if long > 1 and random.random() < 0.25:
            blade(wall, column, first, random)


def blade(wall, column, first, random):
    """A blade or two of grass out of it."""
    for up in range(1, int(random.integers(2, 5))):
        aside = column + (up > 2) * int(random.choice((-1, 1)))
        if first - up >= 0 and 0 <= aside < wall.width:
            wall.rgb[first - up, aside], wall.solid[first - up, aside] = MOSS[4 if up > 1 else 2], True


# creepers: [column, how long, how full (0 to 2)] of each strand, and the pad they come out of

CREEPERS = {
    'long': dict(wide=15, pad=(2, 12), strands=((5, 36, 2), (10, 13, 1))),
    'pair': dict(wide=22, pad=(0, 21), strands=((4, 24, 1), (16, 30, 2), (12, 9, 0))),
    'curtain': dict(wide=33, pad=(0, 32), strands=((3, 12, 1), (8, 17, 2), (14, 11, 1), (20, 21, 2), (25, 14, 1), (30, 8, 0))),
    'short': dict(wide=19, pad=(0, 18), strands=((4, 8, 1), (9, 13, 1), (15, 6, 0))),
}


def strand(pixels, spec, frame, seed):
    """A stem that wanders a pixel each way, its leaves to one side and then the other, the lower the
    looser: it swings from its top."""
    column, long, full = spec
    for row in range(long):
        swing = (row / 30) ** 1.4 * 1.7 * np.sin(2 * np.pi * (frame / FRAMES + seed / 7))
        x = int(round(column + np.sin(row / 3.1 + seed * 2) * 0.9 + swing))
        tone = 4.2 - 2.4 * row / long
        dab(pixels, 2 + row, x, tone - 0.8)
        side = 1 if (row // 3 + seed) % 2 else -1
        leaf = (row % 3 < 2) and row < long - 1
        if leaf:
            dab(pixels, 2 + row, x + side, tone + (0.8 if side < 0 else -0.2))
        if leaf and full and (row % 3 == 0 or full > 1) and row < long * (0.45 + 0.2 * full):
            dab(pixels, 2 + row, x + 2 * side, tone + (0.4 if side < 0 else -0.6))


def dab(pixels, row, x, tone):
    if 0 <= row < pixels.shape[0] and 0 <= x < pixels.shape[1]:
        pixels[row, x] = (*MOSS[int(np.clip(round(tone), 0, 5))].astype(int), 255)


def pad(pixels, left, right, seed):
    """The mat a creeper comes out of: ragged at its top, in lumps, thin at both ends."""
    random = np.random.default_rng(seed)
    lumps = noise((64, 16), (7, 8), seed)[0] + noise((64, 16), (3, 8), seed + 1)[0] * 0.5
    for x in range(left, right + 1):
        ends = min(x - left, right - x)
        first = int(ends < 2 or random.random() < 0.3)
        deep = 2 + int(ends > 2) + int(round(max(lumps[x], -0.6) * 2.4))
        for row in range(first, max(deep, first + 1)):
            dab(pixels, row, x, 4.6 - row * 0.75 + random.normal(0, 0.45))


def creeper(name, frame):
    spec = CREEPERS[name]
    tall = max(long for _, long, _ in spec['strands']) + 4
    pixels = np.zeros((tall, spec['wide'], 4), np.uint8)
    for i, one in enumerate(spec['strands']):
        strand(pixels, one, frame, i + len(name))
    pad(pixels, *spec['pad'], len(name) * 3)

    return Image.fromarray(pixels)


def growths():
    return {f'creeper-{name}-{frame}': creeper(name, frame) for name in CREEPERS for frame in range(FRAMES)}
