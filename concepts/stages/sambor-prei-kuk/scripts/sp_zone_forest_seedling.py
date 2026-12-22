"""A seedling of the Dry Forest's great trees close to the eye, dark against the lit ground: for `fo-front.png`
(sp_zone_forest_front.py)."""
import numpy as np

from sp_zone_forest_ink import put

FERN = ['101a1f', '18282b', '243a38', '3a5046', '6d6a40', 'a8894a']
# a root's or a stem's bark, from its cracks to its sunny edge
UMBER = ['12181e', '1f2225', '31292a', '45352c', '5c4632', '7d6142']


def big_leaf(array, base, angle, long, tone):
    """one broad leaf of a young dipterocarp: its rib pale, a half in the sun and a half in shade, veins across it"""
    ux, uy = np.cos(angle), np.sin(angle)
    for along in np.arange(0, long, 0.5):
        half = 3.1 * np.sin(np.pi * min(1, along / long) ** 1.15) ** 0.8
        for across in np.arange(-half, half + 0.1, 0.5):
            x, y = base[0] + ux * along - uy * across, base[1] + uy * along + ux * across
            sunny = across * (-1 if ux > 0 else 1) > 0
            vein = int(along + abs(across) * 0.8) % 4 == 0
            step = tone + sunny - vein + (sunny and abs(across) > half - 0.8)
            put(array, round(x), round(y), FERN[int(np.clip(step, 0, 5))])

    for along in np.arange(0, long - 1, 0.5):
        put(array, round(base[0] + ux * along), round(base[1] + uy * along), FERN[4])


def seedling(array, at, tall, count, chance):
    """a thin stem and big leaves off it, the low ones drooping"""
    foot = array.shape[0] - 1
    for y in range(tall - 4):
        put(array, at + round(np.sin(y / 5)), foot - y, UMBER[4])
        put(array, at + 1 + round(np.sin(y / 5)), foot - y, UMBER[2])

    for i in range(count):
        up = 5 + (tall - 9) * i / (count - 1)
        way = -1 if i % 2 else 1
        lift = -0.95 + 1.35 * (1 - i / (count - 1)) + chance.uniform(-0.12, 0.12)
        angle = lift if way > 0 else np.pi - lift
        long = chance.uniform(15, 19) * (1 - 0.35 * i / count)
        big_leaf(array, (at + way, foot + 1 - up), angle, long, 2 if way < 0 else 1)
