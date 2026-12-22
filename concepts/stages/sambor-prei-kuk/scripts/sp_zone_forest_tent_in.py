"""What is seen through the open flaps of the raiders' tent (sp_zone_forest_tent.py): its back cloth in cool shade
with one fold the day comes through, a rolled mat, and a small oil lamp whose light lies on both and on the floor. Never
darker than a hood, so whoever stands before it keeps his outline.
"""
import math

from sp_zone_forest_ink import put

# the back cloth from the light through its fold to its shade; the same steps where the lamp is on it
SHADE = ['7c9490', '5f7a7c', '4a646a', '3b535a', '304750']
AMBER = ['f0c080', 'd09a60', 'a07a54', '786450', '566058']
MAT = ['c8b080', '9c8a64', '74705a', '4a5450']
BOWL = ['c47c54', '8a5238', '4a3834']
FLAME = ['fff4c8', 'ffc860', 'f08838']
# where the lamp stands, from the opening's right side and over the foot
LAMP_IN, LAMP_UP = 5, 6


def fold(x, y):
    """the back cloth hangs in folds from its ridge; the third of them has a seam the day comes through"""
    wave = math.sin(x * 1.15 + 0.6 * math.sin(y / 6))

    return 0 if 0.86 < wave and y % 7 else 1 if wave > 0.5 else 3 if wave < -0.55 else 2


def lit(x, y, lamp, frame):
    """how far the lamp's light is worn down at a point: 0 beside it, 4 and over none"""
    far = math.hypot(x - lamp[0], (y - lamp[1]) * 0.8)
    breath = (0.0, 0.7, 0.3, 1.0, 0.5, 0.2)[frame]

    return (far + 0.8 * math.sin(x * 2.1 + y * 1.7) - breath) / 2.3


def inside(array, rows, opening, frame):
    foot = rows[1]
    lamp = (round(opening(foot - 2)[1]) - LAMP_IN, foot - LAMP_UP)
    for y in range(*rows):
        gap = opening(y)
        if not gap:
            continue

        left, right = round(gap[0]), round(gap[1])
        for x in range(left, right + 1):
            floor = y >= foot - 3
            step = 2 + (x + y) % 2 if floor else min(4, fold(x, y) + (x < left + 2) + (y < rows[0] + 16))
            near = lit(x, y, lamp, frame)
            put(array, x, y, AMBER[min(4, int(near) + (step > 2))] if near < 3.6 else SHADE[step])

        # the flap's own thickness, in shade
        put(array, right + 1, y, SHADE[4])
        put(array, left, y, SHADE[4])

    mat(array, round(opening(foot - 5)[0]) + 1, foot)
    oil_lamp(array, lamp, foot, frame)


def mat(array, left, foot):
    """a sleeping mat rolled up and tied, its end toward us"""
    for dy, long in ((5, 6), (4, 8), (3, 8), (2, 8)):
        for dx in range(long):
            put(array, left + dx + (dy == 5), foot - dy, MAT[3 if dx == 5 or dy == 2 else 0 if dy == 5 else 1 + (dx < 1)])

    # the end of the roll, turned to the lamp
    put(array, left + 7, foot - 3, MAT[0])
    put(array, left + 6, foot - 4, MAT[0])


def oil_lamp(array, lamp, foot, frame):
    """a clay bowl on a brick, its flame leaning as the air moves"""
    x, lean = lamp[0], (0, 0, 1, 0, -1, 0)[frame]
    for dx in range(-3, 4):
        put(array, x + dx, foot - 2, BOWL[1 if dx < 2 else 2])
        put(array, x + dx, foot - 3, BOWL[0 if dx < 1 else 1])

    for dx in range(-2, 3):
        put(array, x + dx, foot - 4, BOWL[0 if dx < 1 else 1])

    put(array, x, foot - 5, FLAME[1])
    put(array, x, foot - 6, FLAME[0])
    put(array, x + lean, foot - 7, FLAME[1])
    put(array, x + lean, foot - 8, FLAME[2])
    if frame in (1, 3):
        put(array, x + lean, foot - 9, FLAME[2])
