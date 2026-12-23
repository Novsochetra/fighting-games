"""Ferns and hanging creepers, frond by frond, as light from 0 to 1."""
import numpy as np


def spot(light, x, y, tone):
    x, y = int(round(x)), int(round(y))
    if 0 <= y < light.shape[0] and 0 <= x < light.shape[1]:
        light[y, x] = tone


def frond(light, root, angle, long, droop, tone, thick=1.0):
    """A bent rib with leaflets on both sides, longest near its foot, the upper ones lit."""
    x, y = root
    for step in range(int(long)):
        share = step / long
        turn = angle + droop * share ** 1.5
        x, y = x + np.cos(turn), y - np.sin(turn)
        spot(light, x, y, tone - 0.1)
        reach = thick * (long * 0.22) * np.sin(np.pi * min(1, 0.18 + share * 0.86))
        if step % 2:
            continue

        for side, shade in ((1, 0.14), (-1, -0.12)):
            for i in range(1, int(reach) + 1):
                spot(light, x + np.cos(turn + side * 1.15) * i, y - np.sin(turn + side * 1.15) * i, np.clip(tone + shade, 0, 1))


def fern(light, x, foot, size, seed, tone=0.6):
    random = np.random.default_rng(seed)
    count = random.integers(6, 9)
    for i, angle in enumerate(np.linspace(2.75, 0.4, count) + random.uniform(-0.12, 0.12, count)):
        side = -1 if angle < np.pi / 2 else 1
        long = size * random.uniform(0.75, 1.1) * (1 - 0.18 * abs(angle - np.pi / 2))
        frond(light, (x, foot), angle, long, side * random.uniform(0.6, 1.1), tone - 0.08 * (i % 2))

    return light


def creeper(light, x, top, long, seed, tone=0.5):
    """A thin stem that hangs down, a leaf to the left and the right of it in turn."""
    random = np.random.default_rng(seed)
    sway, place = random.uniform(0, 6), float(x)
    for i in range(int(long)):
        place = x + 1.6 * np.sin(i / 9 + sway)
        spot(light, place, top + i, tone - 0.2)
        if i % 4 == 1 and i > 3:
            side = 1 if (i // 4) % 2 else -1
            size = 3 if i < long * 0.7 else 2
            for step in range(1, size + 1):
                spot(light, place + side * step, top + i + step // 2, tone + (0.2 if side < 0 else 0.02))
                spot(light, place + side * step, top + i + step // 2 + 1, tone - 0.08)

    return light


def liana(long, seed):
    """One creeper by itself, thick at its top, to hang from the leaves and sway."""
    light = np.full((long, 15), np.nan)
    creeper(light, 7, 0, long, seed, 0.46)
    for y in range(long // 2):
        solid = np.flatnonzero(~np.isnan(light[y]))
        if len(solid) == 1 and solid[0] + 1 < light.shape[1]:
            light[y, solid[0] + 1] = 0.14

    return light
