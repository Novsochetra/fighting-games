"""The Lion Terrace face's masonry (sp_zone_terrace_face.py): the flags' lit edge, the wall of stones
of every length in its own shade, the base course standing out under it, and a half step at each rise
of the floor.
"""
from sp_zone_terrace_stone import STONE, WARM, Paint, block

WARM_RAMP = STONE[:2] + WARM + STONE[6:]
# a course's stones: long slabs mostly, some middling, and small chinkers between them
LENGTHS = [((16, 35), 0.55), ((9, 16), 0.3), ((4, 8), 0.15)]
HOLE = 0.035


def length_of(rng):
    pick, total = rng.random(), 0
    for (low, high), share in LENGTHS:
        total += share
        if pick < total:
            return int(rng.integers(low, high))

    return 12


def stone_of(rng, shade=0):
    """a stone's ramp and the step of its face; `shade` steps deeper for a wall the sun misses"""
    pick = rng.random()
    if pick < 0.14:
        return WARM_RAMP, 4 + shade

    if pick < 0.3:
        return STONE, 3 + shade

    return STONE, (5 if pick > 0.88 else 4) + shade


def flags(paint, left, right, walk, rng):
    """the flags' edge: a sunlit lip, the stone's own front, its undercut"""
    x = left
    while x < right:
        length = length_of(rng) + 6
        level = walk(x)
        length = min(length, next((end - x for end in range(x + 1, x + length) if walk(end) != level), length))
        block(paint, x, level, length, 5, STONE, rng, base=2)
        x += length


def hole(paint, x, y, width, height):
    """a stone gone from the wall: its socket in shade, deepest at the top, its sill catching light"""
    for row in range(height):
        for column in range(width):
            tone = STONE[9] if row == 0 or column == 0 else STONE[6] if row == height - 1 else STONE[8]
            paint.put(x + column, y + row, tone)

        paint.put(x + width - 1, y + row, STONE[6] if row else STONE[8])


def courses(paint, left, right, top_of, bottom_of, rng):
    """courses of stones of every length, clipped to the wall between the band and the base course"""
    wall = Paint(right - left, 40, left, 176)
    row = 189
    while row < 216:
        height = int(rng.integers(5, 8))
        x = left - int(rng.integers(0, 12))
        while x < right:
            length = length_of(rng)
            if rng.random() < HOLE and length < 20:
                hole(wall, x, row, length, height)
            else:
                ramp, base = stone_of(rng, shade=1)
                block(wall, x, row, length, height, ramp, rng, base)

            x += length

        row += height

    for x in range(left, right):
        for y in range(top_of(x), bottom_of(x)):
            if wall.solid(x, y):
                paint.put(x, y, wall.tone(x, y))


def base_course(paint, left, right, top_of, foot, rng):
    """the course that stands out at the wall's foot: its sunlit top, then long blocks to the ground"""
    x = left
    while x < right:
        length = int(rng.integers(20, 46))
        top = top_of(x)
        length = min(length, next((end - x for end in range(x + 1, x + length) if top_of(end) != top), length))
        for column in range(x, x + length):
            paint.put(column, top, STONE[0] if (column - x) % 23 else STONE[2])
            paint.put(column, top + 1, STONE[2])
            paint.put(column, top + 2, STONE[6])

        block(paint, x, top + 3, length, foot - top - 3, STONE, rng, base=5)
        x += length


def half_steps(paint, steps, rng):
    """a lower step at each rise, so the floor comes down to the fight in two"""
    left, right = steps
    block(paint, left, 180, 10, 4, STONE, rng, base=2)
    block(paint, right - 10, 180, 11, 4, STONE, rng, base=2)
    for row in range(176, 184):
        paint.put(left - 1, row, STONE[5])
        paint.put(right, row, STONE[1])
