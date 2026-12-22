"""Bricks the raiders let fall on their way through the camp and never picked up: two flat, one leaning on them, a broken
one and its crumbs, in the straws of the floor.

    dress/fo-spill.png   its foot 3 rows under the walk line

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_spill.py
"""
from sp_zone_forest_ink import LIT, RUST, TEAL, blade, canvas, chances, outlined, put, saved, shadow_under

WIDTH, FLOOR = 42, 13
# (its left, the row it lies on, how long, how far its right end is up, does it end broken), the furthest back first
BRICKS = [(9, 12, 10, 0, False), (21, 12, 9, 0, False), (13, 7, 10, 0, False), (27, 10, 10, -4, False), (1, 12, 6, 0, True)]
CRUMBS = [(33, 12), (38, 11), (39, 12), (20, 12), (8, 12)]
THICK = 4


def brick(array, place, long, lift, broken):
    left, foot = place
    for along in range(long):
        up = round(lift * along / (long - 1))
        tall = THICK - (1 if broken and along > long - 3 else 0)
        for row in range(tall):
            far = along >= long * 0.6
            tone = RUST[far] if row == tall - 1 else RUST[4] if row == 0 or along == long - 1 else RUST[2 + far]
            put(array, left + along, foot - up - row if lift > 0 else foot + up - row, tone)

    put(array, left + 1, foot - THICK + 1, LIT[0])
    put(array, left + long - 1, foot + (round(lift) if lift < 0 else 0), TEAL[1])


def spill():
    array, chance = canvas(WIDTH, FLOOR + 3), chances(17)
    for left, foot, long, lift, broken in BRICKS:
        one = canvas(WIDTH, FLOOR + 3)
        brick(one, (left, foot), long, lift, broken)
        outlined(one, TEAL[4])
        seen = one[..., 3] > 0
        array[seen] = one[seen]

    for x, y in CRUMBS:
        put(array, x, y, RUST[1])
        put(array, x + 1, y, RUST[4])

    for x in (0, 19, 32, 40):
        blade(array, x, FLOOR - 1, chance.randint(3, 5), chance)

    shadow_under(array, 3)

    return array


if __name__ == '__main__':
    saved(spill(), 'dress/fo-spill.png')
