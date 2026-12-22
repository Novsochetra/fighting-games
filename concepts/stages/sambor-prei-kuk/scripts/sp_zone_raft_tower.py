"""The eight-sided tower the raft comes in to, laid plane by plane for its size: the left side in the sun, the front
between, the right one in cool shade; a clean cornice to every tier, short courses in close tones, moss lying on
the ledges, and leaves, never figures, round its door (sp_zone_raft_tower_door.py). Called by
sp_layers_west_raft.py; its candle is lit by sp_zone_raft_light.py.
"""
import numpy as np

from sp_layers_west_kit import image

SIZE, MIDDLE = (83, 112), 41
# each side's bricks, from full light to the shade under a ledge; then the door's sandstone, the moss, the dark within
LEFT, FRONT, RIGHT, STONE, MOSS, VOID = range(6)
RAMPS = [
    [(246, 220, 168), (234, 194, 138), (218, 170, 116), (190, 140, 98), (148, 106, 84), (104, 86, 80)],
    [(222, 160, 108), (200, 130, 86), (178, 108, 74), (148, 90, 68), (110, 76, 68), (74, 68, 72)],
    [(112, 104, 98), (84, 88, 92), (66, 78, 86), (52, 68, 78), (42, 58, 68), (36, 50, 60)],
    [(232, 222, 184), (204, 196, 160), (166, 164, 138), (124, 132, 118), (84, 102, 100), (58, 76, 82)],
    [(168, 168, 104), (134, 142, 88), (102, 118, 82), (76, 98, 80), (60, 82, 78), (48, 66, 72)],
    [(60, 72, 78), (46, 60, 68), (38, 52, 62), (38, 52, 62), (38, 52, 62), (38, 52, 62)],
]
# (first row, half its width, rows of its cornice, rows of its wall), from the crown down
TIERS = [(2, 12, 0, 5), (7, 18, 3, 8), (18, 24, 3, 10), (31, 30, 3, 11), (45, 35, 6, 61)]
# moss: (first column from the middle, row, how wide, how far it hangs)
PATCHES = [(-17, 8, 9, 3), (-3, 19, 9, 2), (-29, 32, 11, 5), (8, 46, 13, 4), (-34, 46, 7, 3), (18, 32, 8, 4), (13, 19, 6, 3)]


class Drawing:
    """a tone (0 the lightest) on a ramp, pixel by pixel, so age and shade can be laid over the whole of it"""

    def __init__(self, size):
        width, height = size
        self.ramp, self.tone = np.full((height, width), -1), np.zeros((height, width))

    def put(self, dx, y, ramp, tone):
        x = MIDDLE + dx
        if 0 <= y < self.ramp.shape[0] and 0 <= x < self.ramp.shape[1]:
            self.ramp[y, x], self.tone[y, x] = ramp, tone

    def shade(self, dx, y, more):
        x = MIDDLE + dx
        if 0 <= y < self.ramp.shape[0] and 0 <= x < self.ramp.shape[1]:
            self.tone[y, x] += more

    def picture(self):
        steps = np.clip(np.rint(self.tone), 0, 5).astype(int)
        colours = np.array(RAMPS, float)[self.ramp, steps]
        solid = (self.ramp >= 0) * 255.0

        return image(np.dstack([colours * (solid[..., None] > 0), solid]))


def side_of(dx, half):
    # eight-sided and square on: its front takes four parts of ten, its sides the rest
    return LEFT if dx < -half * 0.42 else FRONT if dx <= half * 0.42 else RIGHT


def wall(out, top, foot, half, rng):
    """short bricks, two rows and a joint to a course, fired a little unlike each other"""
    for y in range(top, foot):
        course, joint = (y - top) // 3, (y - top) % 3 == 2
        bricks = np.random.default_rng(course * 31 + half)
        x = -half - int(bricks.integers(0, 5))
        while x <= half:
            long, fired = int(bricks.integers(3, 6)), bricks.choice((0, 0, 0, 0.7, -0.7), p=(0.3, 0.2, 0.2, 0.2, 0.1))
            for dx in range(max(x, -half), min(x + long, half + 1)):
                seam = joint and rng.random() < 0.72 or dx == x and bricks.random() < 0.4
                out.put(dx, y, side_of(dx, half), 1.2 + fired * 0.8 + seam * 0.8)

            x += long

    turn = int(half * 0.42)
    for y in range(top, foot):
        # where two sides meet, one catches the light and the next is in its shade
        for dx, tone in ((-half, 0), (-turn - 1, 0.2), (-turn, 2.6), (turn, 0.6), (turn + 1, 3.2), (half, 3)):
            out.put(dx, y, side_of(dx, half), tone)


def cornice(out, top, half, rows):
    """ledges stepping out over the wall: sun on the first, its own tone, then the shade it throws"""
    plan = [(2, 0), (2, 1.4), (1, 3)] if rows == 3 else [(2, 0), (2, 1), (1, 3.2), (1, 0.6), (0, 2), (0, 3)]
    for i, (out_by, tone) in enumerate(plan):
        for dx in range(-half - out_by, half + out_by + 1):
            out.put(dx, top + i, side_of(dx, half), tone)

    for dx in range(-half, half + 1):
        out.shade(dx, top + rows, 2.4)
        out.shade(dx, top + rows + 1, 1.1 if dx % 5 else 0)

    # a low square block stands in from each end of the ledge, a leaf where two sides meet: no corner turns up
    for dx, blocks in ((-half + 2, ((1, 1),)), (-int(half * 0.42), ((1, 1), (2, 0))), (int(half * 0.42), ((1, 1), (2, 0))), (half - 2, ((1, 1),))):
        for up, wide in blocks:
            for i in range(-wide, wide + 1):
                out.put(dx + i, top - up, side_of(dx + i, half), 0.4 + (i > 0) * 1.4)


def window(out, left, top, wide, tall, ramp):
    # blind: a dark recess with a stepped head, the jamb across from the sun lit
    for y in range(top, top + tall):
        inset = 1 if y == top and wide > 2 else 0
        for x in range(left + inset, left + wide - inset):
            out.put(x, y, VOID, 0 if x > left and y > top + 1 else 2)

        out.put(left + wide, y, ramp, 0)
        out.put(left - 1, y, ramp, 2.6)

    for x in range(left - 1, left + wide + 1):
        out.put(x, top + tall, ramp, 0)


def openings(out):
    for top, half, rows, tall in TIERS[1:4]:
        first, high = top + rows + 3, tall - 5
        window(out, -1, first, 3, high, FRONT)
        window(out, -round(half * 0.74), first + 1, 2, high - 1, LEFT)
        window(out, round(half * 0.68), first + 1, 2, high - 1, RIGHT)


def aged(out, rng):
    """rain and sun over all of it: broad patches a tone up or down, a chip gone from a ledge's end"""
    height, width = out.tone.shape
    ys, xs = np.mgrid[0:height, 0:width].astype(float)
    broad = sum(np.sin(xs * a + ys * b + c) for a, b, c in ((0.17, 0.11, 0.4), (-0.09, 0.21, 2.0), (0.31, -0.07, 4.1)))
    brick = np.isin(out.ramp, (LEFT, FRONT, RIGHT))

    # no stain on the sunlit side of the body: dark on pale there reads as a figure
    stained = (broad > 1.35) & ((out.ramp != LEFT) | (ys < 50))
    out.tone += brick * np.where(stained, 0.8, np.where(broad < -1.5, -0.6, 0))
    # it is lighter toward the crown and stands in the shade of the trees at its foot
    out.tone += brick * np.clip((ys - 88) / 14, 0, 1.2)
    for top, half, rows, _ in TIERS[1:]:
        for side in (-1, 1):
            for i in range(int(rng.integers(1, 4))):
                out.ramp[top - 2:top + 1, MIDDLE + side * (half + 2 - i)] = -1


def mossed(out, rng):
    """moss lies along a ledge in one patch, its lower edge hanging in a few points"""
    for left, top, wide, hang in PATCHES:
        for i in range(wide):
            deep = max(1, round(hang * np.sin((i + 0.7) / wide * np.pi) + rng.uniform(-0.8, 1.0)))
            for j in range(-1, deep):
                out.put(left + i, top + j, MOSS, 0.4 + (j > 0) + (left + i > 12) * 1.6 + (j == deep - 1) * 0.8)
