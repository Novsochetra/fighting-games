"""What the moat's round tower is made of at the sizes it is seen from farther off (sp_zone_raft_round_tower.py): tiers
that swell out under their own shoulders and turn from the sun to the shade, a porch with a blind window on each, a
small palace in relief on the body, the leaf gable, the door.
"""
import numpy as np

LIT, FRONT, SHADE, STONE, MOSS, VOID = range(6)
# where its front starts and ends, and where the sun is lost, in shares of its half width
TURNS = (-0.5, 0.46)


def side_of(dx, half):
    return LIT if dx < half * TURNS[0] else FRONT if dx <= half * TURNS[1] else SHADE


def round_tone(dx, half):
    # round, not three flat boards: each side a little darker toward the next, the far edge lit by the sky
    across = dx / max(1, half)
    if across < TURNS[0]:
        return 0.7 + (across + 1) * 1.6

    if across <= TURNS[1]:
        return 1.3 + max(0, across - 0.1) * 2.8

    return 2.3 if across < 0.84 else 1.5


def fired(brick, course):
    # a brick paler or darker than the ones beside it, the same one every time
    spin = np.sin(brick * 12.9898 + course * 78.233) * 43758.5453
    chance = spin - np.floor(spin)

    return -0.9 if chance < 0.16 else 0.8 if chance > 0.8 else 0


def wall(out, top, foot, half):
    """short bricks, two rows and a joint seen here and there, a groove and a lit pilaster at each turn of the wall"""
    course = out.plan.course
    for y in range(top, foot + 1):
        number, joint = (y - top) // course, (y - top) % course == course - 1
        for dx in range(-half, half + 1):
            brick = (dx + half + number % 2 * 2) // 3
            worn = joint and fired(brick, number + 40) > -0.5
            out.put(dx, y, side_of(dx, half), round_tone(dx, half) + fired(brick, number) + worn * 0.9)

    first, last = (round(half * turn) for turn in TURNS)
    for y in range(top, foot + 1):
        chip = fired(y // 3, half) > 0.5
        out.put(-half, y, STONE, 0.4 + chip)
        out.put(first - 1, y, STONE, 1 + chip)
        out.put(first, y, FRONT, 4.2)
        out.put(last - 1, y, FRONT, 0.4 + chip)
        out.put(last, y, FRONT, 3.6)
        out.put(last + 1, y, SHADE, 3.8)
        out.put(half, y, SHADE, 1.2 + chip * 0.8)


def shoulder(out, top, halves):
    """each tier swells out to the next in worn stone courses: sun along the top of each, a gap where a block is gone,
    then the deep line it throws on the wall under it"""
    for number, half in enumerate(halves):
        last = number == len(halves) - 1
        for dx in range(-half, half + 1):
            ramp = side_of(dx, half)
            block = fired((dx + 60 + number * 2) // 3, half)
            # a deep groove runs round the body's under its first two courses, broken where it has worn
            groove = len(halves) > 4 and number == len(halves) - 2
            tone = 3.8 + block if groove else (0.3 if number % 2 == 0 else 1.7) + block * 0.9 + last * 0.6
            out.put(dx, top + number, ramp if ramp == SHADE else STONE, tone + (ramp == SHADE) * 0.6)

    half, foot = halves[-1], top + len(halves)
    for dx in range(-half + 1, half):
        out.shade(dx, foot, 3.4 if fired(dx // 2, foot) < 0.5 else 1.4)
        out.shade(dx, foot + 1, 0.9)


def wings(out):
    """halfway down the body a carved slab stands out of each side, seen on its edge"""
    half, top, foot = out.plan.wings
    for y in range(top, foot):
        end = y in (top, foot - 1)
        for i in range(1 if end else 2):
            out.put(-half - 1 + i, y, STONE, 0.4 + i * 1.4 + (y % 3 == 0) * 1.2)
            out.put(half + 1 - i, y, SHADE, 1 + i * 1.6 + (y % 3 == 0))

        out.shade(-half + 1, y, 2.4)


def porch(out, middle, top, foot, wide):
    """a window in a frame of its own that stands out of the tier: a hood over it, a sill under it, and on the front the
    dark red recess it leaves on either side"""
    shaded, half = middle > 0, wide // 2
    stone = SHADE if shaded else STONE
    left = middle - half
    if middle == 0 and wide > 2:
        for y in range(top, foot + 1):
            for dx in (-half - 3, -half - 2, half + 2, half + 3):
                out.put(dx, y, FRONT, 4.6 if y < top + 2 else 3.6)

    for y in range(top, foot):
        for x in range(left, left + wide):
            out.put(x, y, VOID, 5 if y == top or x == left else 3.6)

        out.put(left + wide, y, stone, 0.6)
        out.put(left - 1, y, stone, 1.8)

    for x in range(left - 1, left + wide + 1):
        out.put(x, top - 1, stone, 0.2)
        out.put(x, foot, stone, 0.6)


def relief(out, middle, top, foot):
    """a small palace carved on each side of the body: a stepped roof over one dark door, no more"""
    ramp = SHADE if middle > 0 else LIT
    tall, roof = foot - top, round((foot - top) * 0.52)
    for y in range(top, foot):
        down = y - top
        half = min(3, 1 + down * 3 // max(1, roof)) - (down < 2) if down < roof else 2
        for dx in range(-half, half + 1):
            tone = -0.4 if dx == -half else 3.6 if down < roof and down % 3 == 2 else 1.8
            out.put(middle + dx, y, ramp, tone + (middle > 0) * 0.8)

        out.put(middle + half + 1, y, ramp, 4.2)

    for y in range(top + roof + 1, foot - 1):
        out.put(middle, y, VOID, 4)
        if tall > 14:
            out.put(middle + 1, y, VOID, 3)

    for dx in range(-3, 4):
        out.put(middle + dx, foot, ramp, 0.2 + (middle > 0))
        out.shade(middle + dx, foot + 1, 2)


def gable(out):
    """the steep leaf gable over the door: brick within, a thick rope of pale leaves along its lower edge that curls out
    at its foot, and the shade it throws on the wall behind"""
    top, foot, reach = out.plan.gable
    tall = foot - top
    for i in range(tall):
        half = round(reach * ((i + 0.6) / tall) ** 0.9)
        rope = 1 + (i > tall * 0.45) + (i > tall * 0.7) if reach > 8 else 1
        for dx in range(-half, half + 1):
            edge = half - abs(dx)
            leaf = (i + abs(dx)) % 3 == 0
            if edge < rope:
                out.put(dx, top + i, STONE, 0.2 + leaf * 2.4 + (dx > 0) * 0.8 + (edge > 0) * 0.5)
            else:
                out.put(dx, top + i, FRONT, 1 + fired((dx + 40) // 3, i // 2) + (edge == rope) * 2.4 + (dx > half * 0.5) * 0.6)

        out.shade(half + 1, top + i, 2.2)
        out.shade(half + 2, top + i + 1, 1.2)

    if reach > 8:
        for side in (-1, 1):
            for dx, up, tone in ((0, 1, 1), (1, 1, 0), (1, 2, 1), (2, 2, 0), (2, 3, 1), (2, 4, 0), (1, 5, 0), (0, 0, 2), (1, 0, 2)):
                out.put(side * (reach + dx - 1), foot - up, STONE, tone + (side > 0) * 1.2)


def door(out):
    """a lintel of leaves on two round posts with their capitals, and between them the dark a lamp hangs in"""
    top, first, foot, half = out.plan.door
    posts = 3 if half > 3 else 1
    wide = half + posts
    for y in range(top, first):
        for dx in range(-wide, wide + 1):
            leaf = (dx * 2 + (y - top) * 3) % 5 < 2 and top < y < first - 1
            out.put(dx, y, STONE, 0 if y == top else 4 if y == first - 1 else 1.3 + leaf * 1.5 + (dx > wide * 0.4) * 0.8)

    for y in range(first, foot + 1):
        ring = posts > 1 and (y - first) % 5 == 1
        for dx in range(-wide, wide + 1):
            if abs(dx) <= half:
                # the lamp's red on the passage wall, less of it toward the floor and the sunward jamb
                down = y - first
                out.put(dx, y, VOID, 4 if down < 2 or dx == -half else 1.6 + max(0, down - 9) * 0.14 + (dx + down) % 2 * 0.3)
            elif posts == 1:
                out.put(dx, y, STONE, 0.2 if dx < 0 else 1.8)
            else:
                turn = abs(dx) - half - 1
                lit = (3, 0, 0.8)[turn] if dx < 0 else (0.6, 1.6, 3.2)[turn]
                out.put(dx, y, STONE, lit + ring * 1.6)

    if posts > 1:
        for dx in range(-wide - 1, wide + 2):
            if abs(dx) > half:
                out.put(dx, first, STONE, 0.2 + (dx > 0))
                out.put(dx, first + 1, STONE, 3 + (dx > 0))
