"""Stalagmites, stalactites and the groups they stand in, on the stone of pb_dress_cave_stone.

A stalagmite is a stack of rounded caps, each running over the one below in a fringe of drips; a
stalactite is a fluted taper with a ragged edge; both are lit from the upper left.
"""
import numpy as np

from pb_dress_cave_stone import CREAM, Stone


def tone_at(across, down):
    light = -0.7 * across - 0.55 * down
    for edge, tone in ((0.42, 5), (-0.02, 4), (-0.4, 3), (-0.7, 2)):
        if light > edge:
            return tone

    return 1


def dome(stone, centre, top, half, tall):
    """A rounded cap, `tall` rows from its crown to where its drips begin."""
    for step in range(tall):
        down = step / max(tall - 1, 1) * 2 - 1
        width = half * np.sqrt(max(0.1, 1 - min(down, 0) ** 2))
        wobble = stone.rng.integers(-1, 2) * (0.6 if step % 3 == 0 else 0)
        for x in range(int(round(centre - width + wobble)), int(round(centre + width)) + 1):
            across = (x - centre) / max(width, 1)
            stone.put(x, top + step, tone_at(across * 0.9, down) + stone.flute[x % stone.width] * (down > -0.3))


def fringe(stone, centre, top, half, reach):
    """Tongues of stone run down from a cap's rim, a dark gap between them."""
    x = int(round(centre - half))
    while x <= centre + half:
        wide = int(stone.rng.integers(1, 3))
        length = int(stone.rng.integers(1, reach + 1))
        across = (x - centre) / max(half, 1)
        base = 5 if across < -0.2 else 4 if across < 0.35 else 3 if across < 0.7 else 2
        for i in range(wide):
            for step in range(length):
                stone.put(x + i, top + step, base if step < length - 1 else base - 1)
        stone.put(x + wide, top, 2)
        stone.put(x + wide, top + 1, 1)
        x += wide + 1


def stalagmite_on(stone, x, foot, height, half, lean=0.0):
    """Caps from the foot up, each as wide as the cone is at its height."""
    low, crown = foot, foot - height + 1
    while low > crown + 3:
        share = (foot - low) / height
        width = max(2.6, half * (1 - share) ** 0.7 * stone.rng.uniform(0.9, 1.08))
        tall = int(np.clip(width * 1.5, 6, max(6, low - crown + 1)))
        top = max(crown, low - tall + 1)
        centre = x + lean * (foot - low) + stone.rng.uniform(-0.8, 0.8)
        dome(stone, centre, top, width, low - top + 1)
        if low < foot:
            fringe(stone, centre, low + 1, width - 0.5, int(np.clip(width * 0.8, 2, 7)))
        low = top + int((low - top) * 0.3)
        if top == crown:
            break


def stalagmite(height, half, seed=5, ramp=CREAM, lean=0.0):
    width = int(half * 2 + 7 + abs(lean) * height * 2)
    stone = Stone(width, height, ramp, seed)
    stalagmite_on(stone, width // 2 - lean * height / 2, height - 1, height, half, lean)

    return stone.picture()


def group(width, height, spikes, ramp=CREAM, seed=3, apron=True):
    """Spikes as (x, height, half width), back ones first, a shade darker the farther back."""
    out = None
    for index, (x, tall, half) in enumerate(spikes):
        stone = Stone(width, height, ramp, seed + x + index)
        stalagmite_on(stone, x, height - 1, tall, half)
        if index < len(spikes) - 2:
            stone.tone[stone.tone > 1] -= 1
        layer = stone.picture()
        out = layer if out is None else (out.alpha_composite(layer) or out)

    if apron:
        stone = Stone(width, height, ramp, seed + 99)
        x = 5
        while x < width - 5:
            tall = int(stone.rng.integers(5, 10))
            dome(stone, x, height - tall, float(stone.rng.uniform(4, 6.5)), tall)
            x += int(stone.rng.integers(5, 9))
        out.alpha_composite(stone.picture())

    return out
