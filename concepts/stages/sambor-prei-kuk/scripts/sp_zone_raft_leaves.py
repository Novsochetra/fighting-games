"""Leaves drawn a hand at a time and heaped into clumps, each clump lit on its upper left and cool under it: the great
trees of the islets (sp_zone_raft_trees.py) and the boughs nearest the eye (sp_zone_raft_near.py).
"""
import numpy as np

# blue-teal shade, the leaf's own colour, the sun on it
RUST = [(38, 58, 62), (62, 72, 58), (96, 86, 54), (134, 110, 62), (170, 138, 74), (204, 172, 96), (232, 208, 136)]
OLIVE = [(32, 56, 62), (48, 70, 60), (72, 86, 58), (100, 108, 64), (134, 136, 76), (170, 166, 94), (206, 198, 126)]
# nearest the eye, in the bank's own shade: never darker than a deep olive-teal
NEAR = [(30, 52, 58), (38, 66, 64), (54, 82, 64), (78, 100, 66), (108, 122, 72), (146, 150, 86), (192, 186, 108)]
# a leaf is a hand of seven fingers, as the painting's own are: each finger's pixels from the middle out, the ones
# toward the sun first
HAND = [
    [(-1, 0), (-2, -1), (-3, -1), (-4, -2)], [(-1, -1), (-1, -2), (-2, -3), (-2, -4)], [(0, -1), (0, -2), (1, -3), (1, -4)],
    [(-1, 1), (-2, 1), (-3, 2), (-4, 2)], [(1, -1), (2, -1), (3, -2), (4, -3)], [(1, 0), (2, 1), (3, 1), (4, 1)], [(0, 1), (1, 2), (1, 3)],
]
# the same leaf near the eye: longer fingers, two pixels wide where they are broadest
BROAD = [
    [(-1, 0), (-2, -1), (-3, -1), (-4, -1), (-4, -2), (-5, -2), (-6, -3)], [(-1, -1), (-2, -2), (-2, -3), (-3, -4), (-3, -5), (-4, -6)],
    [(0, -1), (0, -2), (1, -3), (1, -4), (2, -5), (2, -6)], [(-1, 1), (-2, 1), (-3, 2), (-4, 2), (-5, 3), (-6, 3)],
    [(1, -1), (2, -1), (3, -2), (4, -2), (5, -3), (6, -3)], [(1, 0), (2, 1), (3, 1), (4, 2), (5, 2), (6, 3)],
    [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5)],
]


def leaf(out, x, y, tone, leaves, turn, hand=HAND):
    # its shade on what lies under it, then its fingers, the four toward the sun a tone up
    def ink(step):
        return leaves[int(np.clip(round(step), 0, len(leaves) - 1))]

    for number, finger in enumerate(hand):
        for dx, dy in finger:
            if number > 2:
                put(out, x + (-dy if turn else dx) + 1, y + (-dx if turn else dy) + 1, ink(tone - 1.6))

    put(out, x, y, ink(tone))
    for number, finger in enumerate(hand):
        for step, (dx, dy) in enumerate(finger):
            dx, dy = (dy, dx) if turn else (dx, dy)
            put(out, x + dx, y + dy, ink(tone + (0.8 if number < 3 else 0 if number < 5 else -0.7)))
            if step < len(finger) - 2:
                put(out, x + dx + 1, y + dy, ink(tone))


def put(out, x, y, colour):
    if 0 <= y < out.shape[0] and 0 <= x < out.shape[1]:
        out[y, x] = (*colour, 255)


def clump(out, box, leaves, rng, hand=HAND):
    """a mass of leaves: its shade first, then hand on hand of them from its cool lower right up to its lit crown"""
    middle_x, middle_y, wide, tall, tone = box
    count = round(wide * tall / (8 if hand is HAND else 13))
    angle, far = rng.uniform(0, 2 * np.pi, count), np.sqrt(rng.uniform(0, 1, count))
    spots = np.stack([np.cos(angle) * far, np.sin(angle) * far], axis=1)
    for number, (dx, dy) in enumerate(spots[np.argsort(-(spots[:, 0] * 0.5 + spots[:, 1]))]):
        toward = -(dx * 0.55 + dy * 0.85)
        level = tone + toward * 1.9 + rng.normal(0, 0.35) + (0.9 if rng.random() < 0.1 else 0)
        leaf(out, round(middle_x + dx * wide), round(middle_y + dy * tall), level, leaves, number % 2, hand)


def settled(out):
    # a pixel unlike all four beside it takes the colour most of them have: a leaf is a shape, not a sprinkle
    flat = np.pad(out, ((1, 1), (1, 1), (0, 0)))
    codes = (flat * (1, 256, 65536, 16777216)).sum(axis=2)
    beside = np.stack([np.roll(codes, step, axis) for step, axis in ((1, 0), (1, 1), (-1, 0), (-1, 1))])
    alone = (codes != 0) & (beside != codes).all(axis=0)
    for y, x in zip(*np.nonzero(alone)):
        kinds, counts = np.unique(beside[:, y, x], return_counts=True)
        code = kinds[counts.argmax()]
        flat[y, x] = [code // 256 ** place % 256 for place in range(4)]

    return flat[1:-1, 1:-1]
