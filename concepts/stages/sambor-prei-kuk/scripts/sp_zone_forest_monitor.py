"""The monitor of the Dry Forest's creek: a young Bengal monitor, 35 from snout to tail and half a man's length, warming
itself on the one stone of the dry bed the sun comes in to. Seen from its side, dark bands over its back, its tail over
the stone's edge with a bend in it and a tip that is never still, its tongue tasting the air.

    dress/fo-monitor-0..6.png   at rest, tail tip out, tail tip in; tongue out, tongue down; head up, head up and
                                tongue out; the stone's foot on the last row but one

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_monitor.py
"""
import numpy as np

from sp_zone_forest_boughs import smoothed
from sp_zone_forest_ink import GRASS, LIT, TEAL, blade, canvas, chances, is_solid, outlined, put, saved, shadow_under
from sp_zone_forest_stones import SANDSTONE, stone

WIDTH, HEIGHT, LEFT, TOP = 50, 28, 7, 15
# from the sun on its back to the cool under it
HIDE = ['f6e2a6', 'cca866', '997a48', '604c34', '3e4038', '30424a']
FAR_LEG = ['5e5440', '444a42']
EYE, TONGUE, INK = '12181a', 'b04a34', '1a2226'
# hip to shoulder: (x, y, half its thickness), its feet on row 14
BODY = [(15, 12, 1.6), (19, 11.4, 2.3), (23, 11, 1.9)]
TAILS = [
    [(-0.4, 22.6, 0.3), (-1.4, 19.4, 0.4), (0.6, 16, 0.6), (5, 13.6, 0.7), (10.5, 12.9, 1.0)],
    [(-4.4, 21, 0.3), (-2.6, 18.6, 0.4), (0.4, 15.8, 0.6), (5, 13.6, 0.7), (10.5, 12.9, 1.0)],
    [(2, 21.4, 0.3), (-0.8, 20, 0.4), (0.4, 16.2, 0.6), (5, 13.6, 0.7), (10.5, 12.9, 1.0)],
]
NECKS = [[(25.6, 9.6, 1.4), (28, 8, 1.1)], [(25.2, 8.8, 1.4), (27, 5.6, 1.1)]]
# hip or shoulder, knee, foot
NEAR_LEGS = [((15, 12), (12, 12), (13, 14)), ((23, 11), (26, 12), (25, 14))]
FAR_LEGS = [((17, 13), (19, 13), (19, 14)), ((22, 12), (21, 13), (21, 14))]


def trunk(array, points):
    for x, y, half in smoothed(points, 16):
        for dy in np.arange(-half, half + 0.01, 0.5):
            side = dy / max(0.6, half)
            tone = 0 if side < -0.6 else 1 if side < -0.1 else 2 if side < 0.45 else 3 if side < 0.8 else 5
            ringed = (x + y * 0.4) % 5.2 < 1.9 and side < 0.5
            put(array, LEFT + round(x), round(y + dy), HIDE[min(5, tone + (2 if ringed else 0))])


def leg(array, joints, tones):
    for (x0, y0), (x1, y1) in zip(joints, joints[1:]):
        steps = max(abs(x1 - x0), abs(y1 - y0))
        for i in range(steps + 1):
            x, y = LEFT + round(x0 + (x1 - x0) * i / steps), round(y0 + (y1 - y0) * i / steps)
            put(array, x, y, tones[0])
            put(array, x + 1, y, tones[1])

    x, y = joints[-1]
    put(array, LEFT + x + 2, y, tones[0])


def head(array, neck):
    x, y = LEFT + round(neck[-1][0]), round(neck[-1][1])
    for dy, start, end, tone in ((-1, 0, 5, 0), (0, 0, 8, 1), (1, 1, 7, 3)):
        for dx in range(start, end):
            put(array, x + dx, y + dy, HIDE[tone])

    put(array, x + 3, y, EYE)
    put(array, x + 6, y, HIDE[3])

    return x + 8, y + 1


def tongue(array, at, down):
    x, y = at
    for dx, dy in ((0, 0), (1, down), (2, down - 1 + down), (2, down + 1)):
        put(array, x + dx, y + dy, TONGUE)


def bed_stone(array):
    """a flat grey stone in two layers, the sun along its top, the bed's dry grass at its foot"""
    chance = chances(5)
    stone(array, (LEFT + 7, TOP + 5), (33, 6), chance, SANDSTONE)
    stone(array, (LEFT + 3, TOP), (29, 7), chance, SANDSTONE)
    for x in range(LEFT + 5, LEFT + 28):
        if is_solid(array, x, TOP + 1):
            put(array, x, TOP, 'f4e6b0' if chance.random() < 0.8 else LIT[0])
            put(array, x, TOP + 1, LIT[0] if x < LEFT + 20 else LIT[3])

    outlined(array, TEAL[4])
    for x, tall in ((LEFT + 36, 5), (LEFT + 38, 7), (LEFT + 41, 4)):
        blade(array, x, TOP + 10, tall, chance)

    put(array, LEFT + 22, TOP + 2, GRASS[3])
    shadow_under(array, 2)


def monitor(tail, raised, tasting):
    beast = canvas(WIDTH, HEIGHT)
    for joints in FAR_LEGS:
        leg(beast, joints, FAR_LEG)

    trunk(beast, TAILS[tail] + BODY + NECKS[raised])
    for joints in NEAR_LEGS:
        leg(beast, joints, (HIDE[2], HIDE[4]))

    mouth = head(beast, NECKS[raised])
    outlined(beast, INK)
    if tasting is not None:
        tongue(beast, mouth, tasting)

    array = canvas(WIDTH, HEIGHT)
    bed_stone(array)
    solid = beast[..., 3] > 0
    array[solid] = beast[solid]

    return array


FRAMES = [(0, 0, None), (1, 0, None), (2, 0, None), (0, 0, 0), (1, 0, 1), (0, 1, None), (2, 1, 0)]

if __name__ == '__main__':
    for frame, pose in enumerate(FRAMES):
        saved(monitor(*pose), f'dress/fo-monitor-{frame}.png')
