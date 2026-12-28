"""Timber and rope of the Numbering Yard, in tones of their own ramps: a beam seen from its side, its end
grain, a rope round a stone, a blank tag, and the yard's hanging strip of bearers, planks, ropes and sand."""
import numpy as np

from bc_kit_shade_hang import TALL, WIDE, spread, stones_of
from bc_kit_shade_matter import noise, paint, sheet_of


def beam(out, spot, size, random):
    """A length of timber seen from its side: lit along its top, long broken grain, a knot, dark below."""
    (x, y), (wide, tall) = spot, size
    height, width = out.shape
    grain = noise((max(64, wide), 16), (13, 2), int(random.integers(1e6)))
    for row in range(tall):
        base = 5.4 if row == 0 else 0.8 if row == tall - 1 else 3.9 - row * 0.35
        for column in range(wide):
            tone = base + (np.sign(grain[row, column]) * 0.8 if abs(grain[row, column]) > 0.35 and row < tall - 1 else 0)
            tone = tone + (0.9 if column == 0 else -1.6 if column == wide - 1 else 0)
            out[(y + row) % height, (x + column) % width] = tone
    if tall > 3 and wide > 20:
        knot = x + int(random.uniform(0.2, 0.8) * wide)
        out[(y + tall // 2) % height, knot % width], out[(y + tall // 2) % height, (knot + 1) % width] = 1.4, 2.0


def beam_end(out, spot, size, random):
    """The end of a bearer: a square of end grain, one ring in it, lit above and on the left."""
    (x, y), (wide, tall) = spot, size
    height, width = out.shape
    own = random.uniform(-0.4, 0.4)
    for row in range(tall):
        for column in range(wide):
            edge = row in (0, tall - 1) or column in (0, wide - 1)
            tone = 3.4 + own if not edge else 4.8 if row == 0 or column == 0 else 1.2
            tone -= 1.1 if not edge and (row + column) % 3 == 2 else 0
            out[(y + row) % height, (x + column) % width] = tone


def cord(out, points):
    """A twisted rope two pixels thick along whole points: light and dark by turns along it."""
    height, width = out.shape
    for i, (x, y) in enumerate(points):
        if 0 <= y < height:
            out[y, x % width] = 3.6 if i % 4 < 2 else 2.6
            out[y, (x + 1) % width] = 2.2 if i % 4 < 2 else 1.2


def rope(out, stone, random):
    """A rope tied round a stone, its knot on the face and its two ends hanging."""
    x = int(stone.x + random.uniform(-0.25, 0.25) * stone.wide)
    top, tall = int(stone.y - stone.tall / 2), int(stone.tall)
    cord(out, [(x, (top + i) % out.shape[0]) for i in range(tall)])
    knot = top + tall // 2
    for dy, dx, tone in ((0, -1, 3.8), (0, 0, 3.6), (0, 1, 2.6), (0, 2, 1.4), (1, -1, 3.0), (1, 2, 1.0), (2, -2, 3.2), (3, -2, 2.4), (4, -3, 2.8), (2, 3, 2.6), (3, 3, 2.0), (4, 4, 1.6)):
        out[(knot + dy) % out.shape[0], (x + dx) % out.shape[1]] = tone


def tag(string, paper, stone, random):
    """A blank tag on a short string."""
    height, width = paper.shape
    x, y = int(stone.x + random.uniform(-0.3, 0.3) * stone.wide), int(stone.y - stone.tall / 2) + 1
    string[y % height, x % width], string[(y + 1) % height, x % width] = 3.0, 2.0
    for row in range(6):
        for column in range(-2, 3):
            paper[(y + 2 + row) % height, (x + column) % width] = 0.6 if row == 5 or column == 2 else 8 if row < 3 else 7
    paper[(y + 3) % height, x % width] = 1.0


YARD_CLUSTERS = ((24, 22, 23), (88, 14, 12), (148, 24, 30), (226, 16, 13), (292, 22, 26), (352, 14, 12), (412, 26, 32), (486, 15, 13), (548, 24, 24), (618, 16, 13), (684, 25, 31),
                 (742, 14, 14))


def slack(out, ends, sag):
    """A rope hung from two places: it falls to its lowest between them."""
    first, last = ends
    points = []
    for x in range(first, last + 1):
        share = (x - first) / (last - first)
        y = round(3 + sag * 4 * share * (1 - share))
        before = points[-1][1] if points else y
        points += [(x, step) for step in range(before, y, 1 if y > before else -1)] + [(x, y)]
    cord(out, points)


def frayed(out, x, foot, random):
    cord(out, [(x + round(0.8 * np.sin(y * 0.2 + x)), y) for y in range(1, foot)])
    for dx, tone in ((-1, 3.0), (0, 4.0), (1, 2.4), (2, 3.2)):
        out[foot:foot + int(random.integers(2, 5)), (x + dx) % WIDE] = tone


def running_sand(out, x, foot, random):
    """Sand that runs out of a joint: a thin thread, broken lower down, with a few grains beside it."""
    for y in range(4, foot):
        if random.random() > (y / foot) ** 2 * 0.75:
            out[y, x] = 5.0 - y / foot * 1.6
        if random.random() < 0.12:
            out[y, (x + random.choice((-1, 1))) % WIDE] = 3.8


def plank_end(out, x, size, lean):
    """The end of a loose plank that hangs down from between the stones, lit down its left."""
    wide, long = size
    for y in range(2, long):
        start = x + round(lean * y)
        for column in range(wide):
            tone = 4.8 if column == 0 else 1.0 if column == wide - 1 else 3.4 - (y * 7 + column * 5) % 11 // 9
            out[y, (start + column) % WIDE] = 0.9 if y == long - 1 else tone


def rope_ends_and_planks(spec, ramps):
    """The yard's: dressed stones that end at every height, bearers under them, and what is loose."""
    random = np.random.default_rng(61)
    stone = stones_of(YARD_CLUSTERS, ((12, (15, 34)), (10, (13, 26)), (9, (10, 20))), spec, ramps['stone'], 63)
    timber, planks, back, front, sand = sheet_of(WIDE, TALL, 5)
    left = 6
    while left < WIDE - 50:
        wide = int(random.integers(34, 84))
        beam(timber, (left, 3), (min(wide, WIDE - 8 - left), 6), random)
        left += wide + int(random.integers(14, 40))
    for i, x in enumerate(spread(13, 71)):
        plank_end(planks, x, (int(random.integers(4, 7)), int(random.integers(16, 38))), random.uniform(-0.16, 0.16))
    for i, x in enumerate(spread(11, 72)):
        slack(back if i % 2 else front, (x, x + int(random.integers(20, 44))), int(random.integers(9, 26)))
    for x in spread(15, 73):
        frayed(front, x, int(random.integers(14, 42)), random)
    for x in spread(17, 74):
        running_sand(sand, x, int(random.integers(22, 46)), random)

    return [(paint(back, ramps['rope']), False), (paint(planks, ramps['wood']), True), (paint(sand, ramps['sand']), False), (stone, True), (paint(timber, ramps['wood']), True),
            (paint(front, ramps['rope']), False)]
