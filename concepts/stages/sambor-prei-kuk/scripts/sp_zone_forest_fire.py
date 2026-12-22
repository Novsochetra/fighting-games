"""The raiders' cook fire in the Dry Forest: a pot hung from three poles over burning logs, its light on the pot's
belly and the poles' inner sides, thin smoke going up past it.

    dress/fo-camp-fire-0..5.png   its foot 3 rows under the walk line

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_fire.py
"""
import math

from sp_zone_forest_ink import RUST, TEAL, canvas, chances, outlined, put, saved, shadow_under

# the flames of the mission's other lamps (sp_lamps.py)
FLAME = ['fff2b2', 'ffa034', 'ff8428', 'd64e1e']
POLE = ['9a7a4c', '6b5538', '40392e', '262a2a']
WARM = ['f0a45a', 'c06a34']
IRON = ['b8c4be', '66787c', '3e5058', '222e36']
SMOKE = ['e0dcc6', 'c0beac', '9ea296']
FRAMES = 6
WIDTH, HEIGHT, FOOT = 42, 66, 63
APEX, MIDDLE = 25, 21


def leg(array, foot, lit):
    """one pole, from its foot to where the three are lashed and a little past it"""
    steps = FOOT - APEX + 6
    for i in range(steps):
        t = i / (steps - 7)
        x, y = foot + (MIDDLE - foot) * t, FOOT - 1 - i
        near = 6 < i < 22 and lit
        put(array, round(x), y, POLE[0] if foot < MIDDLE else WARM[1] if near else POLE[1])
        put(array, round(x) + 1, y, WARM[0] if near and foot < MIDDLE and i % 5 else POLE[1] if foot < MIDDLE else POLE[2])
        put(array, round(x) + 2, y, POLE[2])


def pot(array, top):
    """a round iron pot on its bail, the fire on its belly"""
    rows = [5, 6, 6, 7, 7, 7, 6, 5, 3]
    for x in (-5, 5):
        for i in range(6):
            put(array, MIDDLE + 1 + round(x * i / 6), top - 7 + i, IRON[1])

    for y, half in enumerate(rows):
        for x in range(-half, half + 1):
            tone = IRON[0] if x + half < 2 and y < 6 or x < -half * 0.5 and y == 2 else IRON[1] if x < half * 0.3 else IRON[2]
            tone = WARM[1] if y >= 7 and abs(x) < 4 or y == 8 else tone
            put(array, MIDDLE + 1 + x, top + y, IRON[0] if y == 0 else IRON[3] if y == 1 else tone)

    for x in range(-1, 2):
        put(array, MIDDLE + 1 + x, top + 8, WARM[0])


def logs(array, chance):
    for start, end, y in ((9, 27, FOOT - 3), (16, 34, FOOT - 4), (12, 31, FOOT - 1)):
        for x in range(start, end):
            put(array, x, y, WARM[1] if 15 < x < 28 and x % 3 else RUST[4])
            put(array, x, y + 1, RUST[7] if x % 4 else FLAME[2] if 14 < x < 29 else RUST[8])

    for _ in range(9):
        put(array, chance.randint(13, 30), FOOT - chance.randint(1, 3), FLAME[chance.randint(1, 3)])


def flames(array, frame):
    """tongues of unlike heights; each rises, leans and falls on a beat of its own"""
    turn = frame * 2 * math.pi / FRAMES
    base = FOOT - 3
    tall = {}
    for at, high, beat in ((16, 6, 0.4), (19.5, 10, 2.1), (23, 12, 3.9), (26.5, 8, 5.2), (28.5, 5, 1.2)):
        peak = high * (0.86 + 0.2 * math.sin(turn + beat))
        for y in range(round(peak)):
            share = y / peak
            lean = 1.1 * math.sin(turn * 2 + beat + share * 2) * share
            half = 2.5 * (1 - share) ** 0.75
            for x in range(round(at + lean - half), round(at + lean + half) + 1):
                tall[x, y] = max(tall.get((x, y), 0), 1 - share - 0.24 * abs(x - at - lean) / 2.5)

    for (x, y), heat in tall.items():
        put(array, x, base - y, FLAME[0 if heat > 0.7 else 1 if heat > 0.42 else 2 if heat > 0.2 else 3])


def smoke(array, frame):
    """a few turns of it, each going up by a sixth of the way to the next a frame and coming apart as it goes"""
    for number in range(6):
        way = (number + frame / FRAMES) / 6
        y = round(APEX + 4 - way * 26)
        x = MIDDLE + 6 + 4 * way + 2.6 * math.sin(way * 7)
        size = 1.6 + 1.7 * way
        for dy in range(-2, 3):
            for dx in range(-round(size), round(size) + 1):
                if abs(dx) + abs(dy) > size or (dx * 2 + dy + number) % 5 == 0 and way > 0.5:
                    continue

                put(array, round(x + dx + dy * 0.6), y + dy, SMOKE[0 if dx + dy < -1 else 2 if dx + dy > 1 else 1], 225 - round(120 * way))


def cook_fire(frame):
    chance = chances(95)
    array = canvas(WIDTH, HEIGHT)
    leg(array, 24, False)
    logs(array, chance)
    outlined(array, TEAL[4])
    flames(array, frame)
    front = canvas(WIDTH, HEIGHT)
    pot(front, FOOT - 24)
    leg(front, 6, True)
    leg(front, 36, True)
    for x in range(-2, 4):
        put(front, MIDDLE + x, APEX, WARM[1] if x < 1 else POLE[2])
        put(front, MIDDLE + x, APEX + 2, POLE[0] if x < 1 else POLE[2])

    outlined(front, TEAL[4])
    solid = front[..., 3] > 0
    array[solid] = front[solid]
    shadow_under(array, 3)
    smoke(array, frame)

    return array


if __name__ == '__main__':
    for frame in range(FRAMES):
        saved(cook_fire(frame), f'dress/fo-camp-fire-{frame}.png')
