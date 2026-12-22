"""The trunk that lies by the Dry Forest's way in, seen square from its side: its top in the sun, its bark in furrows that
run its length, its belly in cool shade. Its near end is torn into pale splinters, its far one stands dark; a limb was
sawn off toward the eye, so one round of rings shows, and brackets of fungus have come out under it.

    dress/fo-fallen.png

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_fallen.py
"""
import numpy as np

from sp_zone_forest_ink import blade, canvas, chances, put, saved, shadow_under

WIDTH, HEIGHT = 70, 25
FOOT = HEIGHT - 3
# from the sun on its top to the shade under its belly
BARK = ['e6d29a', 'cdb079', 'aa8a5a', '8a6c48', '6c543c', '504238', '384043', '26353c']
HEART = ['f2e3b6', 'dcc088', 'b48c58', '7a5c40']
RINGS = ['dcc088', 'b48c58', 'e6d29a', '9a744c', 'd2b078']
FUNGUS = ['f0e2b8', 'c9a56c', '7a5c40']
MOSS = ['a8a25c', '7c8050', '56624a']
# how far each row of the torn end reaches out of the bark, from its top down
TORN = [2, 6, 4, 9, 7, 10, 5, 8, 3, 5, 2, 3, 1]
SNAPPED = [1, 3, 2, 5, 3, 4, 6, 3, 4, 2, 3, 1]
# and how far the bark is stripped back from it there
STRIPPED = [0, 3, 5, 2, 4, 7, 3, 1, 4, 6, 2, 1, 0]


def edges(x):
    """its first row and its last at a column: thicker to its root end, a little bowed"""
    top = FOOT - 13 + 2.2 * (x / WIDTH) - 0.9 * np.sin(x / 11) + (0.8 if 24 < x < 31 else 0)

    return int(round(top)), FOOT


def bark(array):
    for x in range(11, WIDTH - 7):
        top, foot = edges(x)
        for y in range(top, foot + 1):
            share = (y - top) / (foot - top)
            put(array, x, y, BARK[int(np.clip(0.4 + share * 6.6, 0, 7))])


def furrows(array, chance):
    """long cracks lying along it, each a dark line under a lit one, broken at uneven lengths"""
    for lane in (0.16, 0.3, 0.44, 0.57, 0.7, 0.84):
        x = 11 + chance.randint(0, 6)
        while x < WIDTH - 9:
            for step in range(chance.randint(6, 15)):
                if x + step >= WIDTH - 8:
                    break

                top, foot = edges(x + step)
                y = round(top + lane * (foot - top) + 0.6 * np.sin((x + step) / 6 + lane * 9))
                tone = int(np.clip(0.4 + lane * 6.6, 0, 7))
                put(array, x + step, y, BARK[min(7, tone + 2)])
                put(array, x + step, y + 1, BARK[max(0, tone - (step % 5 > 0))])

            x += chance.randint(12, 20)


def torn(array):
    for i, long in enumerate(TORN):
        y = edges(11)[0] + i
        for step in range(-STRIPPED[i], long):
            tone = 0 if step > long - 3 else 1 + (i % 2)
            put(array, 10 - step, y, HEART[min(3, tone + (i > 5) + (i > 9))])

    for i, long in enumerate(SNAPPED):
        y = edges(WIDTH - 8)[0] + i
        for step in range(long):
            put(array, WIDTH - 7 + step, y, BARK[min(7, 3 + i // 3)])


def sawn_limb(array, x, y, half=4):
    """the round of a limb sawn off flat toward the eye, its rings round its heart"""
    for dy in range(-half - 1, half + 2):
        for dx in range(-half - 1, half + 2):
            far = np.hypot(dx, dy)
            if far <= half - 0.4:
                put(array, x + dx, y + dy, RINGS[int(far * 1.2) % 5])
            elif far <= half + 0.8:
                put(array, x + dx, y + dy, BARK[2] if dx + dy < 0 else BARK[6])


def stub(array, x, chance):
    """what is left of a limb that went up"""
    top = edges(x)[0]
    for up in range(8):
        lean = up // 3
        for dx in range(4 - up // 4):
            put(array, x + dx + lean, top - up, BARK[(1, 2, 4, 5)[min(3, dx + (up // 4))]])

    put(array, x + 3, top - 8, HEART[0])
    put(array, x + 2, top - 8, HEART[1])


def bracket(array, x, y, wide):
    for dx in range(wide):
        put(array, x + dx, y, FUNGUS[0])
        put(array, x + dx, y + 1, FUNGUS[1] if 0 < dx else FUNGUS[0])

    for dx in range(1, wide - 1):
        put(array, x + dx, y + 2, FUNGUS[2])


def mossed(array, chance):
    """dry moss over its top where the sun leaves it first"""
    for x in range(44, WIDTH - 10):
        if chance.random() < 0.8:
            top = edges(x)[0]
            for down in range(chance.randint(1, 3)):
                put(array, x, top + down, MOSS[min(2, down + chance.choice([0, 0, 1]))])


def fallen():
    chance = chances(77)
    array = canvas(WIDTH, HEIGHT)
    bark(array)
    furrows(array, chance)
    torn(array)
    stub(array, 52, chance)
    mossed(array, chance)
    sawn_limb(array, 27, FOOT - 7)
    for spot in ((40, FOOT - 7, 6), (43, FOOT - 4, 5), (37, FOOT - 3, 4)):
        bracket(array, *spot)

    for x in (4, 6, 9, 34, 36, 61, 63, 66):
        blade(array, x, FOOT, chance.randint(4, 8), chance)

    shadow_under(array, 2)

    return array


if __name__ == '__main__':
    saved(fallen(), 'dress/fo-fallen.png')
