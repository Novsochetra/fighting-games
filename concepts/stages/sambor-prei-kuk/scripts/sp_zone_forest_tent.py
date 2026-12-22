"""The raiders' tent on the Dry Forest's shore, seen from its open end: old grey sailcloth in folds from its peak
to its pegs, one flap thrown back from the lamplit inside (sp_zone_forest_tent_in.py), the side toward their cook fire
warmed by it, and over it, higher than anything else in their camp, the pole with a checked cloth the wind moves.

    dress/fo-camp-tent-0..5.png   its foot 3 rows under the walk line

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_tent.py
"""
import math

from sp_zone_forest_ink import GRASS, TEAL, blade, canvas, chances, outlined, put, saved, shadow_under
from sp_zone_forest_tent_in import inside

WIDTH, HEIGHT = 78, 69
PEAK, FOOT, MIDDLE = 25, 66, 38
# from the cloth the sun is on to the folds of the side it does not reach
CLOTH = ['c3b48c', 'aa9c78', '8d8468', '6f6d5b', '54594f', '3f4a48']
# the same where the cook fire's light is on it
EMBER = ['e2c08a', 'cca674', 'ae8a62', '8e745a', '6e6252', '505048']
KRAMA = ['ceb088', '9c4830', '7a3a2c', '542c28']
MAST = ['be9c54', '8a6a3c', '4a4034']
FRAMES = 6


def slope(y):
    """how far the cloth is from the pole on each side: steep at the peak, sagging out to its pegs"""
    down = (y - PEAK) / (FOOT - PEAK)

    return 2 + 27 * down ** 0.86 + 1.6 * math.sin(down * math.pi)


def opening(y):
    """what is open between the flaps, from its left side to its right"""
    down = (y - PEAK - 9) / (FOOT - PEAK - 9)

    return (MIDDLE - 1 - 4 * down, MIDDLE + 1 + 14 * down ** 0.9) if down > 0 else None


def cloth_tone(x, y):
    """folds run out from the peak; the left side faces the sun, the right one turns from it"""
    along = (x - MIDDLE) / max(4.0, y - PEAK + 3)
    fold = math.sin(along * 17 + 0.5 * math.sin(y / 7))
    tone = 1.1 if x < MIDDLE else 3.3
    tone += 1.1 if fold > 0.72 else -0.9 if fold < -0.55 else 0

    return tone + (0.8 if y > FOOT - 5 else 0) + (0.6 if x < MIDDLE and along < -0.62 else 0)


def fired(x, y, frame):
    """whether the cook fire's light is on this part of its right side: low and out, never twice the same"""
    reach = (0, 2, 1, 3, 1, 2)[frame]

    return x - MIDDLE > 0.66 * slope(y) + (FOOT - y) * 0.1 - reach + 2 * math.sin(y * 0.9 + x * 0.6) and y > FOOT - 22 - reach


def sheet(array, chance, frame):
    for y in range(PEAK, FOOT):
        half = slope(y)
        for x in range(round(MIDDLE - half), round(MIDDLE + half) + 1):
            # its hem hangs a little uneven between the pegs
            if y > FOOT - 1.2 + 0.9 * math.sin(x / 3.1):
                continue

            tone = cloth_tone(x, y) + chance.choice([0, 0, 0, 0.5])
            if x <= MIDDLE - half + 1:
                tone = 0

            warm = fired(x, y, frame)
            put(array, x, y, (EMBER if warm else CLOTH)[max(0, min(5, round(tone) - warm))])


def flap(array):
    """the left flap thrown back: a lit fold lying over the cloth beside the opening"""
    for y in range(PEAK + 10, FOOT - 2):
        left = opening(y)[0]
        wide = 1 + 5.5 * math.sin(math.pi * min(1, (y - PEAK - 10) / 27)) ** 0.8
        for x in range(round(left - wide), round(left) + 1):
            share = (x - left + wide) / wide
            put(array, x, y, CLOTH[4] if share < 0.16 else CLOTH[0] if share < 0.62 else CLOTH[2])


def patch(array, left, top):
    """a square of better cloth sewn on, its stitches round it"""
    for y in range(6):
        for x in range(7):
            put(array, left + x + y // 4, top + y, CLOTH[2 if x and y else 1] if x < 6 else CLOTH[3])

    for i in range(0, 8, 2):
        put(array, left + i, top - 1, CLOTH[4])
        put(array, left + i + 1, top + 6, CLOTH[4])


def ropes(array):
    """a line from each side to its peg, and the peg"""
    for way in (-1, 1):
        x0, y0 = MIDDLE + way * slope(FOOT - 21), FOOT - 21
        x1 = MIDDLE + way * 36
        for i in range(FOOT - 1 - y0):
            put(array, round(x0 + (x1 - x0) * i / (FOOT - 2 - y0)), y0 + i, MAST[1] if i % 3 else MAST[0])

        for dy in range(4):
            put(array, x1, FOOT - 4 + dy, MAST[0] if dy == 0 else MAST[2])


def mast(array):
    for y in range(1, PEAK + 5):
        put(array, MIDDLE, y, MAST[0])
        put(array, MIDDLE + 1, y, MAST[2])

    for x in range(MIDDLE - 1, MIDDLE + 3):
        put(array, x, PEAK - 1, GRASS[1] if x < MIDDLE + 1 else MAST[1])
        put(array, x, PEAK + 1, MAST[1])


def flown(array, frame):
    """the cloth at the pole's top, its waves going out along it"""
    turn = frame * 2 * math.pi / FRAMES
    for i in range(17):
        x = MIDDLE + 2 + i
        lift = (i / 16) * 2.4 * math.sin(turn - i / 2.7) + i * 0.24
        tall = 9 - (i % 4 == 3 and i > 9) - (i > 14)
        for j in range(tall):
            check = (i // 2 + j // 2) % 2
            light = math.cos(turn - i / 2.7) > 0.25
            put(array, x, round(3 + lift) + j, KRAMA[(0 if light else 1) if check else (1 if light else 2)] if j < tall - 1 else KRAMA[3])


def tent(frame):
    chance = chances(90)
    array = canvas(WIDTH, HEIGHT)
    sheet(array, chance, frame)
    inside(array, (PEAK, FOOT), opening, frame)
    flap(array)
    patch(array, MIDDLE + 14, FOOT - 13)
    mast(array)
    flown(array, frame)
    outlined(array, TEAL[4])
    ropes(array)
    for x in (4, 11, 24, 51, 58, 66, 72):
        for dx in range(3):
            blade(array, x + dx, FOOT, chance.randint(2, 5), chance)

    shadow_under(array, 3)

    return array


if __name__ == '__main__':
    for frame in range(FRAMES):
        saved(tent(frame), f'dress/fo-camp-tent-{frame}.png')
