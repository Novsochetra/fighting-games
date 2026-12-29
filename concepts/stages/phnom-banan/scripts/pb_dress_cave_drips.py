"""Stalactites, their clusters and soda straws, lit from the upper left."""
import numpy as np

from pb_dress_cave_stone import CREAM, Stone


def hanging(stone, x, height, half, top=0):
    """One stalactite: a fluted taper with a ragged side and a few rings, a bright drop at its tip."""
    left = right = 0.0
    rings = set(stone.rng.integers(3, max(4, height - 4), max(1, height // 13)).tolist())
    for step in range(height):
        share = step / height
        width = max(0.45, half * (1 - share) ** 0.8)
        left = float(np.clip(left + stone.rng.uniform(-0.45, 0.45), -0.8, 0.8))
        right = float(np.clip(right + stone.rng.uniform(-0.45, 0.45), -0.8, 0.8))
        swell = 1.0 if step in rings else 0.0
        low, high = x - width - left - swell, x + width + right + swell
        stone.row(top + step, (low + high) / 2, (high - low) / 2, lift=1 if step in rings else 0)
        if step - 1 in rings:
            stone.row(top + step, (low + high) / 2, (high - low) / 2, lift=-2)

    stone.put(int(round(x)), top + height - 1, 5)


def stalactite(height, half, seed=7, ramp=CREAM):
    """Its top rows are a wide ragged collar that sits into the roof it hangs from."""
    width = int(half * 2.6 + 9)
    stone = Stone(width, height, ramp, seed)
    centre = width // 2
    for step in range(min(7, height // 3)):
        stone.row(step, centre + stone.rng.integers(-1, 2), half * 1.6 - step * half * 0.11)

    for side, share in ((-1, stone.rng.uniform(0.35, 0.55)), (1, stone.rng.uniform(0.2, 0.4))):
        hanging(stone, centre + side * half, int(height * share), half * 0.55, top=2)

    hanging(stone, centre, height, half)

    return stone.picture()


def cluster(width, height, ramp=CREAM, seed=11, count=None):
    """Stalactites of many lengths from one ragged collar along the roof."""
    stone = Stone(width, height, ramp, seed)
    for x in range(2, width - 2, 3):
        deep = int(stone.rng.integers(3, 7))
        for row in range(deep):
            stone.row(row, x, 4.2 - row * 0.45)

    count = count or max(2, width // 10)
    places = np.linspace(6, width - 7, count)
    for index, x in enumerate(places):
        tall = int(height * stone.rng.uniform(0.3, 0.8))
        if index == count // 3:
            tall = height - 1
        hanging(stone, float(x + stone.rng.integers(-2, 3)), tall, float(stone.rng.uniform(2, 4.5)), top=1)

    return stone.picture()


def straws(width, height, ramp=CREAM, seed=13):
    """Thin soda straws, a bead of water at some of their ends."""
    stone = Stone(width, height, ramp, seed)
    for x in range(1, width - 1):
        stone.put(x, 0, 3)
        stone.put(x, 1, 2 if x % 3 else 1)
        if (x * 7) % 5 < 2:
            stone.put(x, 2, 2)

    x = 2
    while x < width - 2:
        length = int(stone.rng.integers(5, height - 1))
        for step in range(length):
            stone.put(x, step, 4 if step % 7 else 2)
        stone.put(x, length, 5)
        x += int(stone.rng.integers(3, 7))

    return stone.picture(outline=False)
