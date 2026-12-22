"""What holds up the raiders' tunnel in the Dry Forest, one thing each and nothing in pairs:

    dress/fo-pillar-a.png   earth left standing as they dug: big stones, narrow at its waist, one root round it
    dress/fo-pillar-b.png   their shoring: a post on a flat stone under a cap beam, one prop leaning to it

    each from the floor up into the underside over it

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_pillars.py
"""
import numpy as np

from sp_zone_forest_ink import LIT, ROOT, TEAL, canvas, chances, outlined, put, saved
from sp_zone_forest_stones import LATERITE, SANDSTONE, stone

HEIGHT = 52
# hewn wood, from the edge in the light to the belly
TIMBER = ['be9c54', '967858', '7a6038', '5c4a34', '43382e', '2b3b43']
# (left, top, width, height, of laterite): two stones across at its head and its foot, one at its waist
EARTH = [
    (0, 0, 17, 11, True), (18, 0, 16, 12, False), (3, 12, 27, 13, True), (5, 26, 14, 11, False),
    (20, 25, 10, 12, True), (1, 38, 21, 13, True), (23, 38, 12, 13, False),
]


def earth():
    chance = chances(31)
    array = canvas(36, HEIGHT)
    for left, top, width, height, red in EARTH:
        for x in range(left + 1, left + width):
            for y in range(top, min(HEIGHT, top + height + 1)):
                put(array, x, y, TEAL[5])

        stone(array, (left, top), (width, height), chance, LATERITE if red else SANDSTONE)

    # one root, down out of the roof on the right and round to the left foot, a finger parting from it
    wander = [(27 - 19 * (y / 51) ** 1.5 + 1.6 * np.sin(y / 5.5), y, 2 if y < 34 else 1) for y in range(HEIGHT)]
    finger = [(20 + (y - 24) * 0.45 + np.sin(y / 3.5), y, 1) for y in range(24, 43)]
    for x, y, half in [*wander, *finger]:
        for dx in range(-half - 1, half + 2):
            tone = TEAL[4] if dx == half + 1 else None if dx < -half else ROOT[min(4, (dx + half) * 5 // (2 * half + 1))]
            if tone:
                put(array, round(x) + dx, y, tone)

    return outlined(array, TEAL[5])


def timber(array, start, end, half, chance):
    """a hewn length of wood from one point to the other: flat faces, its upper left edge in the light"""
    (x0, y0), (x1, y1) = start, end
    long = np.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / long, (y1 - y0) / long
    # which way across it the light comes from
    sun = -1 if (-uy + ux) > 0 else 1
    checks = [(chance.uniform(0.1, 0.8) * long, chance.randint(5, 12), chance.uniform(-0.5, 0.6)) for _ in range(4)]
    for y in range(array.shape[0]):
        for x in range(array.shape[1]):
            along, across = (x - x0) * ux + (y - y0) * uy, ((x - x0) * -uy + (y - y0) * ux) * -sun / half
            if not (0 <= along <= long and abs(across) <= 1):
                continue

            tone = 0 if across < -0.72 else 1 if across < -0.2 else 2 if across < 0.35 else 3 if across < 0.75 else 5
            if any(at < along < at + run and abs(across - side) * half < 0.55 for at, run, side in checks):
                tone = 4

            put(array, x, y, TIMBER[tone])


def bound(array, x, y, wide):
    """three turns of rope round a joint"""
    for row in range(5):
        for dx in range(wide):
            put(array, x + dx, y + row, LIT[3] if row % 2 == 0 and dx < wide * 0.6 else ROOT[2] if row % 2 == 0 else TIMBER[4])


def shored():
    chance = chances(44)
    array = canvas(44, HEIGHT)
    timber(array, (39, 49), (17, 13), 2.6, chance)
    outlined(array, TEAL[5])

    post = canvas(44, HEIGHT)
    timber(post, (12, 5), (12, 47), 4.4, chance)
    timber(post, (1, 4), (36, 4), 3.4, chance)
    bound(post, 8, 9, 10)

    stone(post, (4, 45), (17, 6), chance, SANDSTONE)
    outlined(post, TEAL[5])
    solid = post[..., 3] > 0
    array[solid] = post[solid]

    return array


if __name__ == '__main__':
    saved(earth(), 'dress/fo-pillar-a.png')
    saved(shored(), 'dress/fo-pillar-b.png')
