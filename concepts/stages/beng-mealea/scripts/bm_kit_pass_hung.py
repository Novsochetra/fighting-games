"""What hangs under the gallery's vaults, painted for its road: the foot of the lintel course, a course
set back in the dark over the opening, corbels that step out of the walls beside it and broken ones
between. The strip is one picture as wide as the road; under a low roof the game shows
only its last rows, so each opening's piece is laid against the strip's foot."""
import numpy as np

from bm_kit_atlas import CELL
from bm_kit_matter import paint
from bm_kit_pass_faces import AIR, tones_of

RIM, DEEP = 5, 29
# from this row down nothing of the road is ever open, so the wall is plain
PLAIN = 218
# broken corbels as (from the middle, how wide, how tall, how much of its foot is off on a slant), a list
# for each course from the lintel down; no two are alike
CORBELS = (
    (((-17, 15, 6, 0), (-1, 18, 7, 0)), ((-11, 21, 6, 0),), ((-3, 11, 6, 3),)),
    (((-20, 38, 5, 0),), ((3, 13, 7, -3),)),
    (((-7, 14, 11, 4),),),
    (((-13, 11, 8, 0), (-1, 12, 13, -4)),),
    (((-12, 26, 7, 0),), ((-10, 14, 6, 0), (5, 6, 4, 0)), ((-8, 9, 5, 2),)),
    (((-10, 20, 6, -5),),),
)


def set_back(labels, name, random):
    """The course behind the lintel, all in shade: a bed of long stones that stops short of the open ends,
    one of them fallen here and there. Over a narrow step of the vault it is only a dark line."""
    width = labels.shape[1]
    x, end = int(random.integers(2, 6)), width - int(random.integers(2, 6))
    narrow = width < 3 * CELL
    while x < end:
        wide = int(random.integers(12, 32))
        wide = end - x if end - x - wide < 9 else wide
        deep = int(random.integers(2, 4)) if narrow or random.random() < 0.14 else int(random.choice((6, 6, 7, 8)))
        labels[RIM:RIM + deep, x:x + wide - (x + wide < end)] = name
        x, name = x + wide, name + 1

    return name


def block(labels, box, name, slant=0):
    """One stone of a corbel, a corner of its foot off on a slant; it stops at the piece's own ends."""
    left, top, wide, tall = box
    for i in range(wide):
        into = i if slant > 0 else wide - 1 - i
        cut = max(0, abs(slant) - into // 2) if slant else int(i in (0, wide - 1))
        if 0 <= left + i < labels.shape[1]:
            labels[top:max(top, min(len(labels), top + tall - cut)), left + i] = name


def shoulder(labels, hand, name, random, most):
    """Corbels that step out of the wall at one end, each course less far than the one it carries."""
    reach, top = int(random.integers(22, 31)), RIM
    while top + 5 <= RIM + most and reach > 6:
        tall = int(random.integers(6, 9))
        joint = int(random.integers(9, 15))
        for first, last in ((0, min(joint, reach)), (joint, reach)):
            if last - first > 5:
                left = first if hand == 0 else labels.shape[1] - last
                block(labels, (left, top, last - first - (hand == 0), tall - 1), name)
                name += 1

        top, reach = top + tall, reach - int(random.integers(7, 12))

    return name


def broken(labels, middle, shape, name, most):
    top = RIM
    for course in shape:
        if top + 4 > RIM + most:
            break

        for off, wide, tall, slant in course:
            block(labels, (middle + off, top, wide - 1, tall), name, slant)
            name += 1

        top += min(tall for _, _, tall, _ in course)

    return name


def piece(edge, spec, order, random):
    """The corbels under one opening as labels, RIM rows of the wall over them left clear."""
    wide, most = edge.right - edge.left, min(DEEP, edge.room) - RIM
    labels = np.full((DEEP, wide), AIR)
    name = set_back(labels, 0, random)
    deepest = labels.copy()
    for hand, end in enumerate(edge.ends):
        if end == 'wall' and wide >= 3 * CELL:
            name = shoulder(labels, hand, name, random, most)

    x = int(random.integers(48, 70)) if edge.ends[0] == 'wall' else int(random.integers(20, 40))
    while x < wide - 30:
        name = broken(labels, x, CORBELS[order[0] % len(CORBELS)], name, most)
        order[0] += 1
        x += int(random.integers(*spec['apart']))

    return labels, deepest


def tones_under(edge, spec, order, random):
    labels, dark = piece(edge, spec, order, random)
    tones = tones_of(labels, spec['stone'], int(random.integers(1 << 30)), wrap=False)
    behind = (labels == dark) & (labels != AIR)
    tones = np.where(behind, np.minimum(tones - spec['set_back'], 1.4), np.minimum(tones, spec['stone']['most']))
    shade = tones[RIM:RIM + spec['cast']]
    shade[:] = np.minimum(shade, 0.8)

    return tones


def strip(road, wall, spec, seed):
    """The whole strip, painted: `wall` is the road's own picture, whose last rows over each opening are
    its first. Openings one over the other share their columns, so the one with the most room is laid
    last. Nothing hangs where the roof lies on something (`held_up`)."""
    random = np.random.default_rng(seed)
    out, order = np.zeros((DEEP, road.width, 4), np.uint8), [0]
    for edge in sorted(road.undersides(), key=lambda one: one.room):
        rows = min(DEEP, edge.room)
        art = paint(tones_under(edge, spec, order, random), spec['inks'])
        columns = np.arange(edge.left, edge.right)
        art[:RIM] = wall[edge.y - RIM:edge.y][:, columns]
        for first, last in spec.get('held_up', ()):
            art[RIM:, (columns >= first) & (columns < last)] = 0

        out[DEEP - rows:, columns] = art[:rows]
        # only a ride's own seam shows the strip whole: a low opening's piece hangs there from plain wall
        out[:DEEP - rows, columns] = wall[PLAIN:PLAIN + DEEP - rows][:, columns]

    return out
