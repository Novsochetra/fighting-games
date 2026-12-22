"""Laying the bricks of a bare wall (`sp_mason.Wall`): its face course by course, the raw core where the facing is
gone from it, and the line round it all."""
import numpy as np

from sp_mason import CORE, COURSE, FACE, STEPS, light_at


def courses(height):
    """each course's top row, from the foot up, so the foot always ends on a whole brick"""

    return list(range(height - COURSE, -COURSE, -COURSE))


def heads(wall, course, start, end):
    """where the bricks of a course part: none over the one under it, and toothed at the wall's corners"""
    low, high = wall.look.length
    corners = [round(share * end) + (2 if course % 2 else -1) for share, *_ in wall.look.sides[:-1]]
    marks, x = {start, end}, start - (course % 2) * (low // 2 + 1) - int(wall.rng.integers(0, 3))
    while x < end:
        x += int(wall.rng.integers(low, high + 1))
        near = min(corners, key=lambda corner: abs(corner - x), default=x)
        x = near if abs(near - x) <= 3 else x
        if start + 3 <= x <= end - 3:
            marks.add(x)

    return sorted(marks)


def brick(wall, box, tone, kind=FACE):
    """one brick and the joint under and after it, lit where it looks up and left, cooler on its far sides"""
    x0, x1, top = box
    wall.laid.append(box)
    rows = slice(max(0, top), max(0, top + COURSE - 1))
    wall.kind[rows, x0:x1 - 1] = kind
    wall.tone[rows, x0:x1 - 1] = tone
    long, (over, near, under, far) = x1 - 1 - x0, (0.0, 1.1, 0.5, -0.9) if wall.lying else (1.1, 0.0, -0.8, -0.6)
    wall.tone[rows, x0] += near
    wall.tone[rows, x1 - 2] += far if long > 3 else 0
    if top >= 0:
        wall.tone[top, x0:x0 + max(2, round(long * 0.8))] += over
        wall.tone[min(top + 1, wall.height - 1), x0] += 0.8

    if 0 <= top + COURSE - 2 < wall.height:
        wall.tone[top + COURSE - 2, x0:x1 - 1] += under

    joint(wall, box, tone, kind)


def joint(wall, box, tone, kind):
    x0, x1, top = box
    worn = wall.rng.random()
    # in the shade a joint is hardly darker than its bricks
    deep = min(1.0, 0.45 + tone / 9)
    bed, head = max(0.6, tone - 2.5 * deep), max(0.6, tone - 2.8 * deep)
    y = top + COURSE - 1
    if 0 <= y < wall.height:
        wall.kind[y, x0:x1] = kind
        wall.tone[y, x0:x1] = bed + (1.2 if worn < 0.22 else 0)

    rows = slice(max(0, top), max(0, top + COURSE - 1))
    wall.kind[rows, x1 - 1] = kind
    wall.tone[rows, x1 - 1] = head + (1.4 if worn > 0.8 else 0)


def laid(wall):
    """the whole face, course by course from its straight sunlit side to its shaded one"""
    for number, top in enumerate(courses(wall.height)):
        middle = min(wall.height - 1, max(0, top + 1))
        marks = heads(wall, number, 0, wall.edge(middle))
        for x0, x1 in zip(marks, marks[1:]):
            tone = light_at(wall, (x0 + x1) / 2, middle) * STEPS + wall.rng.normal(0, wall.look.uneven)
            brick(wall, (x0, x1, top), np.clip(tone, 1.2, STEPS - 1.1))

    return wall


def cored(wall, spans, depth=1.5):
    """the facing gone from some courses: `spans` {course from the foot: (from, to)}. Raw rubble core, set in"""
    rows = {}
    for number, (start, end) in spans.items():
        top = wall.height - COURSE * (number + 1)
        rows[number] = (top, start, end)
        x = start
        while x < end:
            long = int(wall.rng.integers(4, 8))
            stop = end if end - x - long < 3 else x + long
            sun = light_at(wall, (x + stop) / 2, max(0, top))
            tone = np.clip(sun * STEPS - depth + wall.rng.normal(0, 0.9), 1.0, STEPS - 2.5)
            brick(wall, (x, stop, top), tone, CORE)
            x = stop

    for number, (top, start, end) in rows.items():
        lips(wall, rows, number, (top, start, end))


def lips(wall, rows, number, row):
    """what the edge of the hole does to the light: shade under the lip toward the sun and a little beside
    the next one, sun on the ledges across from them"""
    top, start, end = row
    over, under = rows.get(number + 1), rows.get(number - 1)
    deep, slight = (-3.4, -2.2, -0.8), (-1.8, -1.0)
    down, along = (slight, deep) if wall.lying else (deep, slight)
    for x in range(start, end):
        if not over or not over[1] <= x < over[2]:
            for i, step in enumerate(down):
                wall.add(x, top + i, step)

        if not under or not under[1] <= x < under[2]:
            sunlit(wall, x, top + COURSE, 1.0 if wall.lying else 1.8)

    for y in range(max(0, top), min(wall.height, top + COURSE)):
        for i, step in enumerate(along):
            wall.add(start + i, y, step)

        sunlit(wall, end, y, 1.8 if wall.lying else 1.4)


def sunlit(wall, x, y, step):
    if wall.solid(x, y):
        wall.tone[y, x] = min(STEPS, wall.tone[y, x] + step)


def edged(values, lit=(116, 63, 54), dark=(28, 42, 52)):
    """one pixel round it, warm where it borders the sunlit side and dark along the shade"""
    array = np.pad(values, ((1, 1), (1, 1), (0, 0)))
    solid = array[..., 3] > 0
    light = np.where(solid, array[..., :3] @ (0.3, 0.59, 0.11), 0)
    near = np.max([np.roll(light, shift, axis) for axis in (0, 1) for shift in (-1, 1)], axis=0)
    ring = (near > 0) & ~solid
    array[ring, :3] = np.where(near[ring, None] > 130, lit, dark)
    array[ring, 3] = 255

    return array
