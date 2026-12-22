"""What grows on the Lion Terrace's stone: the fig's roots down its joints, ferns out of its cracks,
dry grass and fallen leaves along its lip (sp_zone_terrace_face.py, sp_zone_terrace_floor.py).
"""
import math

from sp_zone_terrace_stone import DRY, FROND, MOSS, ROOT, STONE


def along(points):
    """every pixel of a path through `points`, in order"""
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(steps):
            yield round(x0 + (x1 - x0) * i / steps), round(y0 + (y1 - y0) * i / steps)

    yield points[-1]


def root(paint, points, rng, thick=3):
    """a fig root laid along a path, lit on its upper left, its own shade under it on the stone"""
    for x, y in along(points):
        for i in range(thick):
            tone = ROOT[0] if i == 0 else ROOT[1] if i < thick - 1 else ROOT[2]
            paint.put(x + i, y, tone)

        paint.put(x + thick, y, ROOT[3])
        if paint.solid(x + thick + 1, y):
            paint.over(x + thick + 1, y, STONE[8], 0.5)

    for x, y in list(along(points))[4::9]:
        side = 1 if rng.random() < 0.5 else -1
        length = int(rng.integers(3, 7))
        for i in range(length):
            paint.put(x + (thick if side > 0 else -1) + side * (i // 2), y + i, ROOT[1 if i < 2 else 2])


def tapering(paint, points, wide, rng):
    """a root feeling its way down a face, `wide` where it comes from and a thread where it ends: round, lit on
    its upper left, its own shade on the stone, a hair of it running off into a joint now and then"""
    path = list(along(points))
    for i, (x, y) in enumerate(path):
        ahead = path[min(i + 3, len(path) - 1)]
        behind = path[max(i - 3, 0)]
        level = abs(ahead[0] - behind[0]) > abs(ahead[1] - behind[1])
        across = max(1, round(wide * (1 - i / len(path)) ** 0.7 + rng.uniform(-0.25, 0.25)))
        for j in range(across + 1):
            spot = (x, y + j) if level else (x + j, y)
            if j == across:
                if paint.solid(*spot):
                    paint.over(*spot, STONE[8], 0.75)

                continue

            share = (j + 0.5) / across
            paint.put(*spot, ROOT[0 if share < 0.34 else 1 if share < 0.67 or across == 1 else 2])

    for x, y in path[7::11]:
        side = 1 if rng.random() < 0.5 else -1
        for i in range(int(rng.integers(3, 6))):
            paint.put(x + side * (i + 1) + (wide - 1 if side > 0 else 0), y + (i > 2), ROOT[1 if i < 2 else 2])


def fern(paint, x, y, rng, fronds=4, flip=False):
    """sage fronds springing out of a dark crack, drooping as they reach"""
    for dx in range(-1, 2):
        paint.put(x + dx, y, STONE[9])

    paint.put(x, y + 1, STONE[8])
    for i in range(fronds):
        angle = math.radians(-70 + i * 140 / max(1, fronds - 1) + rng.integers(-8, 9))
        length = int(rng.integers(5, 9))
        for step in range(1, length):
            droop = step * step / (length * 2.2)
            column = x + round(math.sin(angle) * step) * (-1 if flip else 1)
            row = y - round(math.cos(angle) * step * 0.7) + round(droop)
            paint.put(column, row, FROND[0 if step < 3 else 1])
            if step % 2 == 0:
                paint.put(column, row + 1, FROND[2])


def tuft(paint, x, foot, rng, tall=5, dry=True):
    """dry grass in a joint of the flags, standing over the lip"""
    blades = DRY if dry else (MOSS[0], MOSS[1], MOSS[2])
    for i in range(int(rng.integers(3, 6))):
        lean = int(rng.integers(-1, 2))
        height = int(rng.integers(2, tall + 1))
        for row in range(height):
            paint.put(x + i - 2 + (lean if row > height // 2 else 0), foot - row, blades[min(2, row // 2) if row else 2])


def leaf(paint, x, y, rng):
    tone = DRY[int(rng.integers(0, 3))]
    paint.put(x, y, tone)
    paint.put(x + 1, y, tone)
    if rng.random() < 0.5:
        paint.put(x + 1, y - 1, DRY[2])


def creeper(paint, x, y, length, rng):
    """a dry creeper hanging over a lip, its leaves in pairs"""
    for row in range(length):
        column = x + round(math.sin(row / 3.0) * 0.8)
        paint.put(column, y + row, MOSS[2])
        if row % 3 == 1:
            paint.put(column - 1, y + row, MOSS[1])
            paint.put(column + 1, y + row + 1, MOSS[0] if rng.random() < 0.5 else DRY[1])
