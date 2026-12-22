"""The raiders' light in the Dry Forest's tunnel: three ends of candles stuck on bricks, the wax run down them.

    dress/fo-stubs-0..2.png   its foot 3 rows under the walk line

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_stubs.py
"""
from sp_zone_forest_fire import FLAME, POLE
from sp_zone_forest_ink import RUST, TEAL, canvas, chances, outlined, put, saved, shadow_under

WAX = ['f2e6c4', 'd8c8a0', 'a89878', '6e6a58']


def stub(array, x, foot, tall, lit):
    for y in range(tall):
        for dx in range(3):
            put(array, x + dx, foot - y, WAX[dx if y < tall - 1 else 0])

    # the wax that ran down its side
    put(array, x - 1, foot, WAX[1])
    put(array, x + 3, foot, WAX[2])
    put(array, x + 3, foot - 1, WAX[2])
    put(array, x + 1, foot - tall, POLE[3])
    if not lit:
        return

    lean, high = lit
    for y in range(high):
        put(array, x + 1 + (lean if y > 2 else 0), foot - tall - 1 - y, FLAME[0 if y < 2 else 1 if y < high - 1 else 3])

    put(array, x, foot - tall - 2, FLAME[1])
    put(array, x + 2, foot - tall - 2, FLAME[2])


def stubs(frame):
    chance = chances(96)
    array = canvas(30, 24)
    for left, top, wide in ((3, 15, 15), (12, 15, 15), (6, 10, 14)):
        for y in range(5):
            for x in range(wide):
                tone = RUST[0] if y == 0 else RUST[3] if y == 4 or x == wide - 1 else RUST[1 if x < 5 else 2]
                put(array, left + x, top + y, tone if chance.random() > 0.08 else RUST[4])

        for x in range(wide):
            put(array, left + x, top + 5, TEAL[4])

    outlined(array, TEAL[4])
    lights = [((0, 4), (1, 5), (0, 4)), ((1, 5), (0, 4), (-1, 5)), (None, None, None)]
    for (x, foot, tall), lit in zip(((8, 9, 4), (15, 9, 2), (22, 14, 3)), lights):
        stub(array, x, foot, tall, lit[frame])

    shadow_under(array, 3)

    return array


if __name__ == '__main__':
    for frame in range(3):
        saved(stubs(frame), f'dress/fo-stubs-{frame}.png')
