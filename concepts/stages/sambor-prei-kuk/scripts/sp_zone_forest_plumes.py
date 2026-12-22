"""Tall dry grass in seed close to the eye, for `fo-front.png` (sp_zone_forest_front.py): long blades bowed over at its
foot and stalks that lean with the wind, each with a feathered head, dim against the lit ground, the sun along its left."""
import numpy as np

from sp_zone_forest_ink import put

BLADE = ['1c2426', '3a3426', '5c4c2e', '8a6f3c']
HEAD = ['332b22', '594729', '836637', 'b08d4e', 'd2b272']


def arc(at, foot, tall, lean):
    """a stalk's points: straight at first, going over to `lean` at its end"""
    steps = int(tall * 1.4)

    return [(at + lean * (i / steps) ** 2.2, foot - tall * i / steps * (1 - 0.1 * (i / steps) ** 3), i / steps) for i in range(steps + 1)]


def blades(array, at, tall, count, chance):
    foot = array.shape[0] - 1
    for i in range(count):
        side = (i / (count - 1) - 0.5) * 2
        for x, y, t in arc(at + side * 4, foot, tall * chance.uniform(0.34, 0.52), side * 13 + chance.uniform(-2, 2)):
            # past its middle a blade hangs
            droop = 14 * max(0, t - 0.6) ** 1.5 * abs(side)
            put(array, round(x), round(y + droop), BLADE[min(3, 1 + int(t * 1.6) + (side < 0))])
            if t < 0.5:
                put(array, round(x) + 1, round(y + droop), BLADE[0])


def head(array, stalk, long, chance):
    """hairs off the stalk's last part, short at both ends, the ones to the left in the light"""
    part = stalk[-long:]
    for i, (x, y, _) in enumerate(part):
        thick = 2.6 * np.sin(np.pi * min(1, 0.12 + 0.88 * i / long)) ** 0.7
        for dx in np.arange(-thick, thick + 0.1, 0.7):
            tone = 3 if dx < -0.5 else 2 if dx < 0.8 else 1
            put(array, round(x + dx), round(y + abs(dx) * 0.8), HEAD[min(4, tone + chance.choice([-1, 0, 0, 1]))])


def plumes(array, at, tall, count, chance):
    foot = array.shape[0] - 1
    blades(array, at, tall, 9, chance)
    for i in range(count):
        side = (i / (count - 1) - 0.5) * 2
        stalk = arc(at + side * 3, foot, tall * (1 - 0.3 * abs(side - 0.2)) * chance.uniform(0.86, 1.04), 5 + side * 9)
        for x, y, t in stalk:
            put(array, round(x), round(y), BLADE[2 + (t > 0.5)])

        head(array, stalk, chance.randint(9, 13), chance)
