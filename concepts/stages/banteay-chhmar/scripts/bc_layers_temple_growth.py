"""What grows on the old stone, drawn a pixel at a time and lit from the upper left: grass, ferns, creepers
that hang, and round bushes. A ramp is four tones, dark to light.
"""
import numpy as np

from bc_layers_temple_kit import image, put

OLIVE = [(40, 64, 60), (72, 92, 66), (110, 124, 76), (152, 158, 98)]
SAGE = [(58, 82, 78), (86, 108, 94), (118, 136, 110), (152, 164, 130)]
STRAW = [(84, 84, 66), (126, 116, 78), (164, 148, 96), (196, 180, 124)]


def blank(width, height):
    return np.zeros((height, width, 4), np.uint8)


def dot(values, x, y, colour):
    if 0 <= y < values.shape[0] and 0 <= x < values.shape[1]:
        values[y, x] = (*colour, 255)


def grass(width, tall, ramp, seed):
    """Blades that lean both ways from their roots, higher toward the middle of the tuft."""
    rng = np.random.default_rng(abs(seed))
    values = blank(width, tall)
    for i in range(int(width * 1.3)):
        x = rng.uniform(1, width - 1)
        share = 1 - abs(x - width / 2) / (width / 2)
        high = max(2, tall * (0.35 + 0.65 * share) * rng.uniform(0.5, 1))
        lean = rng.uniform(-0.5, 0.5) + (x - width / 2) / width * 0.7
        tone = ramp[int(rng.integers(1, 4))]
        for step in range(int(high)):
            dot(values, int(x + lean * step * step / high), tall - 1 - step, ramp[0] if step == 0 else tone)

    return image(values)


def fern(reach, ramp, seed, droop=0.9):
    """Fronds that rise out of one root and bend over, their leaflets a pixel each side."""
    rng = np.random.default_rng(abs(seed))
    tall = int(reach * 1.5)
    values = blank(reach * 2 + 3, tall)
    fronds = int(rng.integers(6, 9))
    for i in range(fronds):
        turn = np.pi * (0.08 + 0.84 * (i + rng.uniform(0.2, 0.8)) / fronds)
        long = reach * rng.uniform(0.75, 1)
        for step in np.arange(0, long, 0.6):
            x = reach + 1 + np.cos(turn) * step
            y = tall * 0.62 - np.sin(turn) * step * 0.8 + droop * (step / reach) ** 2 * reach * 0.62
            lit = 3 if np.cos(turn) < 0.1 and step > long * 0.3 else 2
            size = 0 if step > long * 0.85 or step < 2 else 1
            for side in range(-size, size + 1):
                dot(values, int(x), int(y) + side, ramp[lit if side < 0 else 1 if side else lit - 1])

    return image(values)


def creeper(long, ramp, seed):
    """One stem that hangs down with small leaf bunches, thinner and barer to its tip."""
    rng = np.random.default_rng(abs(seed))
    values = blank(9, long)
    x = 4.0
    bunch = 0
    for y in range(long):
        x += rng.uniform(-0.3, 0.3) + (4 - x) * 0.05
        dot(values, int(round(x)), y, ramp[0] if y % 5 == 4 else ramp[1])
        if y >= bunch and rng.random() < 0.6 - 0.3 * y / long:
            bunch = y + int(rng.integers(3, 8))
            side = int(rng.choice((-1, 1)))
            for down, across, tone in ((0, 1, 2), (0, 2, 3), (1, 0, 2), (1, 1, 2), (1, 2, 1), (2, 1, 1)):
                dot(values, int(round(x)) + side * across, y + down, ramp[tone])

    return image(values)


def bush(width, tall, ramp, seed, lobes=7):
    """A crown of round lobes, each with its own light on the upper left and shade below."""
    rng = np.random.default_rng(abs(seed))
    values = blank(width, tall)
    order = sorted((rng.uniform(0.3, 0.95), rng.uniform(0.12, 0.88)) for _ in range(lobes))
    for down, across in order:
        radius = min(tall * rng.uniform(0.24, 0.4), width / 3.2)
        # whole lobes only: a crown cut by its own picture shows a ruled edge
        cx = np.clip(across * width, radius * 1.35 + 1, width - radius * 1.35 - 2)
        cy = np.clip(tall * 0.2 + down * tall * 0.62, radius + 1, tall)
        for _ in range(int(radius * radius * 2.6)):
            turn, away = rng.uniform(0, 2 * np.pi), np.sqrt(rng.random()) * radius
            x, y = cx + np.cos(turn) * away * 1.35, cy + np.sin(turn) * away
            light = 1.9 - (y - cy) / radius * 1.1 - (x - cx) / radius * 0.5 + rng.normal(0, 0.4)
            tone = ramp[int(np.clip(light, 0, 3))]
            dot(values, int(x), int(y), tone)
            dot(values, int(x) + 1, int(y), tone)

    return image(values)


def hung(base, x, top, long, ramp, seed, count=5, spread=16):
    """A curtain of creepers from one ledge, long ones in the middle."""
    rng = np.random.default_rng(abs(seed))
    for i in range(count):
        # never at even steps: a curtain of even strands reads as a net
        slot = i * spread / count + rng.uniform(-1.5, 1.5)
        share = 1 - abs(i - (count - 1) / 2) / count
        reach = int(long * (0.4 + 0.6 * share) * rng.uniform(0.75, 1))
        if reach > 4:
            put(base, creeper(reach, ramp, seed * 31 + i), x + int(slot), top + reach)

    return base
