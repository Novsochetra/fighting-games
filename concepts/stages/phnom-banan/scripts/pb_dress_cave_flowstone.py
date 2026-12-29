"""Hanging curtains and flowstone mounds, on the stone of pb_dress_cave_stone."""
import numpy as np

from pb_dress_cave_rock import dome, fringe
from pb_dress_cave_stone import CREAM, Stone


def groove(stone, x, top, length):
    """A long vertical fold: a shadow with a lit edge at its left."""
    at = float(x)
    for step in range(length):
        at += float(stone.rng.uniform(-0.25, 0.25))
        stone.shift(int(round(at)), top + step, -2)
        stone.shift(int(round(at)) - 1, top + step, 1)


def curtain(width, height, ramp=CREAM, seed=21):
    """A sheet of stone folded like cloth, banded as it grew, its lower edge in tongues."""
    stone = Stone(width, height, ramp, seed)
    tips = tongues(width, height, stone.rng)
    phase = 0.0
    for x in range(width):
        phase += 0.55 + float(stone.rng.uniform(-0.15, 0.35))
        fold(stone, x, int(tips[x]), phase)

    for x in range(0, width, 4):
        stone.row(int(stone.rng.integers(0, 3)), x, float(stone.rng.uniform(3, 4.5)))
    stone.weathered()

    for band in range(10, height - 6, 11):
        for x in range(width):
            sag = int(2 * np.sin(x / 6 + band))
            stone.shift(x, band + sag, -1)
            stone.shift(x, band + sag + 1, 1)

    return stone.picture()


def fold(stone, x, tip, phase):
    wave, lean = np.sin(phase), np.cos(phase)
    tone = 4 if lean > 0.4 else 3 if lean > -0.45 else 2
    for row in range(tip):
        stone.put(x, row, tone + int(wave > 0.9) - int(row > tip * 0.82) + int(row < 2))

    stone.put(x, tip - 1, 5 if lean > 0.3 else 3)


def tongues(width, height, rng):
    tips = np.full(width, height * 0.22)
    count = max(2, width // 8)
    for index, centre in enumerate(np.linspace(3, width - 4, count)):
        deep = height if index == count // 2 else height * rng.uniform(0.35, 0.95)
        half = rng.uniform(2.5, 6)
        for x in range(width):
            reach = max(0, 1 - abs(x - centre) / half)
            tips[x] = max(tips[x], deep * reach ** 0.5)

    edge = np.minimum(np.arange(width), np.arange(width)[::-1])

    return np.clip(np.minimum(tips, height * 0.14 + edge * 7), 2, height)


def mound(width, height, ramp=CREAM, seed=31):
    """Flowstone run down in tiers, like a fall that froze: each tier a scalloped lip and its drips."""
    stone = Stone(width, height, ramp, seed)
    tiers = max(2, height // 12)
    for tier in range(tiers):
        crown = int((height - 8) * tier / tiers)
        half = width * 0.5 * (0.42 + 0.56 * (tier + 1) / tiers) - 2
        body(stone, width / 2, crown, half, height)
        scallops(stone, width / 2, crown, half, height)
        if tier == 0:
            dome(stone, width / 2 - half * 0.2, 0, half * 0.75, 7)

    return stone.picture()


def body(stone, centre, crown, half, height):
    for row in range(crown + 3, height):
        widening = min(1.0, (row - crown) / 10)
        stone.row(row, centre, half * (0.86 + 0.14 * widening), lift=-1)

    for x in range(int(centre - half) + 3, int(centre + half) - 2, 5):
        groove(stone, x + int(stone.rng.integers(-1, 2)), crown + 4, int(stone.rng.integers(6, 16)))


def scallops(stone, centre, crown, half, height):
    x = centre - half + float(stone.rng.uniform(3, 7))
    while x < centre + half - 2:
        size = float(stone.rng.uniform(3, 8))
        top = max(0, crown + int(stone.rng.integers(-3, 5)))
        dome(stone, x, top, size, int(size) + 1)
        fringe(stone, x, top + int(size) + 1, size - 0.5, int(np.clip(height - top - 8, 2, 11)))
        x += size * stone.rng.uniform(1.5, 2.5)
