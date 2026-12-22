"""The walls of the Ravine's broken tower (`sp_zone_ravine_prasat.py`): a square shaft of brick with a pilaster at
each corner, two storeys and a scrap of the third, one whole upper corner of it fallen, so that the inside of
its far wall is seen, warm in the sun that comes in there, split from its top down with the sky in the split.
"""
import numpy as np

from sp_zone_ravine_prasat_door import doorway
from sp_zone_ravine_prasat_lay import CORE, COURSE, Tower, stepped
from sp_zone_ravine_prasat_wear import ragged, weathered

FOOT = 144
# (left, right, top, foot) of each storey's field
BODY, UPPER, CROWN = (125, 201, 78, 144), (131, 195, 40, 66), (138, 189, 19, 34)
# where the near wall is broken off: (first column, its first row left)
BROKEN = [
    (0, FOOT), (125, 93), (127, 87), (130, 96), (133, 108), (137, 111), (142, 105), (145, 96), (147, 84), (153, 81), (157, 66),
    (161, 69), (164, 57), (168, 54), (170, 42), (173, 33), (176, 24), (178, 19), (182, 25), (185, 22), (188, 34), (199, 34),
]
FAR = [
    (0, 200), (127, 81), (130, 72), (133, 66), (136, 60), (139, 63), (147, 54), (150, 48), (154, 51), (158, 42), (163, 36), (167, 39), (171, 33), (175, 40),
]
# the split's left side and how wide it is, by row
SPLIT = [(48, 141, 7), (63, 140, 7), (69, 142, 5), (75, 141, 5), (81, 142, 4), (87, 141, 3), (93, 142, 2), (99, 142, 1)]
# the patch of sun on the far wall, by row: from here to its right end
SUNLIT = [(20, 128, 200), (57, 131, 200), (66, 135, 164), (75, 139, 158), (84, 143, 154), (90, 146, 151)]


def storey(tower, box, corner, depth=0.0):
    """a field of brick set back between its two corner pilasters"""
    left, right, top, foot = box
    tower.slab((left, top, right, foot), depth - 0.35)
    tower.shade((left + corner, top, left + corner + 3, foot), -1.5)
    tower.shade((left + corner + 3, top, left + corner + 4, foot), -0.7)
    for near in (left, right - corner):
        tower.slab((near, top, near + corner, foot), depth + 0.45, long=(4, 7))
        for y in range(top, foot):
            tower.add(near, y, 0.8)
            tower.add(near + corner - 1, y, -0.9)

    # what juts out over it all throws its shade down
    for i, step in enumerate((-2.4, -1.9, -1.2, -0.6)):
        tower.shade((left, top + i, right, top + i + 1), step)


def cornice(tower, box, steps, brackets=0):
    """courses stepping out one over the other, the widest uppermost, each with its lit lip"""
    left, right, foot = box
    for i, out in enumerate(steps):
        lit = 1.7 if i == len(steps) - 1 else 0.7
        tower.band((left - out, right + out), foot - COURSE * (i + 1), (lit, -0.3, -2.3))

    # brick ends under the lip, one in and one out
    for x in range(left - 1, right + 1, 5) if brackets else ():
        tower.shade((x + 3, foot - COURSE * brackets, x + 5, foot - COURSE * (brackets - 1)), -1.9)


def plinth(tower):
    for (left, right), top, tones in (
        ((118, 208), 144, (1.6, 0.2, -1.6)), ((121, 205), 147, (-1.2, -0.6, -1.4)), ((119, 207), 150, (1.2, 0, -1.8)),
    ):
        tower.band((left, right), top, tones)

    tower.slab((115, 153, 211, 162), 0.1, long=(6, 11))
    tower.shade((115, 153, 211, 154), -1.5)


def near_wall(tower):
    storey(tower, BODY, 11)
    storey(tower, UPPER, 9, 0.15)
    storey(tower, CROWN, 7, 0.3)
    cornice(tower, (125, 201, 78), (0, 2, 4, 6), brackets=2)
    cornice(tower, (131, 195, 40), (1, 4))


def far_wall():
    """its inside: rubble brick, corbelled in lips toward the crown, dark but where the sun comes in to it"""
    tower = Tower(400, 216, (100, 240), 31)
    tower.slab((127, 24, 193, 117), -2.9, CORE, long=(4, 8), uneven=0.4)
    for y in range(24, 117, 12):
        for i, step in enumerate((1.0, 0, -1.2)):
            tower.shade((127, y + i, 200, y + i + 1), step)

    sun = stepped([(top, left) for top, left, _ in SUNLIT] + [(94, 400)], 216), stepped([(top, right) for top, _, right in SUNLIT] + [(94, 0)], 216)
    tops = stepped(FAR, 400)
    for x in range(400):
        for y in range(216):
            # its edge goes from brick to brick
            row = y // COURSE * COURSE
            jag = (row * 7 + 3) % 4
            if sun[0][row] + jag <= x < sun[1][row] - jag:
                tower.add(x, y, 3.5)

        tower.tone[:tops[x], x] = np.nan
        tower.add(x, tops[x], 1.2)

    for (top, left, wide), (foot, *_) in zip(SPLIT, SPLIT[1:] + [(105, 0, 0)]):
        tower.tone[top:foot, left:left + wide] = np.nan
        for y in range(top, foot):
            tower.add(left - 1, y, -2.2)
            tower.add(left + wide, y, 1.4)

    return tower


def shaded_by(tower, tops):
    """the near wall's shade on the far one, a course deep under its broken edge"""
    for x in range(400):
        for y in range(max(0, tops[x] - 6), min(216, tops[x])):
            tower.add(x, y, -3.6 if tops[x] - y <= 3 else -1.8)


def torn(tower, tops):
    """the thickness of the near wall along the break: raw core, pale where it looks up at the sun"""
    chance = np.random.default_rng(8)
    for x in range(BODY[0] + 1, BODY[1]):
        y = tops[x]
        if not tower.solid(x, y):
            continue

        for i, tone in enumerate((8.4, 7.2, 5.4)):
            tower.put(x, y + i, tone - (x > 184) * 2 - (x % 5 == y % 5) * 1.6, CORE)

        # a step's side: it looks left into the sun, or right away from it
        for side, tone in ((-1, 7.6), (1, 2.2)):
            for down in range(y, min(tops[x + side], y + 24)):
                for i in range(3 if side < 0 else 1):
                    worn = -1.8 if (down % 3 == 2) else chance.uniform(-0.5, 0.5)
                    tower.put(x - side * i, down, tone - i * 1.2 + worn, CORE)


def broken_off(tower):
    tops = stepped(BROKEN, 400)
    for x in range(BODY[0] - 8, BODY[1] + 8):
        tower.tone[:tops[x], x] = np.nan

    torn(tower, tops)

    return tops


def walls():
    near = Tower(400, 216, (128, 204), 12)
    near_wall(near)
    plinth(near)
    weathered(near)
    doorway(near)
    ragged(near, ((UPPER[2] - 6, UPPER[3]), (BODY[2] - 12, FOOT), (FOOT, FOOT + 18)))
    tops = broken_off(near)
    far = far_wall()
    shaded_by(far, tops)

    return near, far
