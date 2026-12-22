"""The raiders' water jar, crate and resin pot (`sprites/lake/sambor-prei-kuk-breakables.png`), whole and then
broken, drawn pixel by pixel in few flat tones: lit from the upper left, teal where they turn away.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_jars.py     lays those six frames into the sheet, nothing else
"""
import numpy as np
from PIL import Image

from sp_basket import FOOT as LAST_ROW, INK, TALL, WIDE, grounded, outlined, put
from sp_edge import eased
from sp_zone_forest_lashing import lashed

CLAY = [(44, 62, 68), (74, 64, 64), (112, 74, 58), (148, 98, 70), (182, 130, 92), (214, 174, 128)]
UMBER = [(42, 58, 64), (66, 60, 60), (98, 70, 58), (128, 90, 68), (160, 118, 84), (198, 160, 118)]
CRUST = [(110, 100, 78), (160, 142, 102), (204, 186, 136), (234, 220, 176)]
WOOD = [(46, 60, 64), (78, 70, 60), (112, 90, 66), (144, 116, 80), (172, 144, 102), (206, 180, 134)]
DARK = (28, 40, 46)
FOOT = LAST_ROW + 1
FIRST = {'jar': 0, 'crate': 2, 'pot': 8}

JAR = [8, 8, 7, 6, 6, 7, 8.6, 9.6, 10.2, 10.5, 10.7, 10.7, 10.6, 10.4, 10.1, 9.7, 9.2, 8.7, 8.2, 7.7, 7.2, 6.8, 6.6, 6.6, 7]
POT = [7, 8, 8, 7, 9, 11, 12.2, 12.8, 13.1, 13.3, 13.3, 13.2, 13, 12.6, 12, 11.2, 10.2, 9, 8, 8]


def clay_at(turn, down):
    """five flat bands round the wall, the lit one a hand's breadth in from its left side"""
    lean = turn + down * 0.34
    if -0.62 < lean < -0.3 and 0.16 < down < 0.42:
        return 5

    for step, edge in ((3, -0.72), (4, -0.08), (3, 0.3), (2, 0.66), (1, 0.95)):
        if lean < edge:
            return step

    return 0


def vessel(values, profile, tones, middle=23, start=0):
    top = FOOT - len(profile)
    for row, half in enumerate(profile):
        if row < start:
            continue

        for x in range(int(np.ceil(middle - half)), int(np.floor(middle + half)) + 1):
            put(values, x, top + row, tones[clay_at((x - middle) / half, row / len(profile))])


def ring(values, row, half, tones, middle=23):
    """a raised band: its lit upper lip, its shade under it"""
    for x in range(middle - half, middle + half + 1):
        turn = (x - middle) / half
        put(values, x, row, tones[5 if turn < 0.1 else 4 if turn < 0.5 else 2])
        put(values, x, row + 1, tones[1 if turn < 0.5 else 0])


def jar():
    values = np.zeros((TALL, WIDE, 4))
    vessel(values, JAR, CLAY)
    top = FOOT - len(JAR)
    ring(values, top, 8, CLAY)
    ring(values, top + 5, 7, CLAY)
    for i, x in enumerate(range(14, 33)):
        put(values, x, top + 10 + (i % 4 in (1, 2)), CLAY[2 if x < 27 else 1])

    return finished(values)


def crust(values, top):
    """the resin that ran over its shoulder and set, each run with its lit side"""
    for x, long in zip(range(14, 33), [2, 4, 5, 5, 3, 2, 4, 7, 8, 7, 4, 2, 3, 5, 6, 5, 3, 3, 1]):
        for row in range(3, 3 + long):
            if values[top + row, x, 3]:
                end = row == 2 + long
                put(values, x, top + row, CRUST[0 if end or x > 29 else 3 if x < 21 and row < 6 else 1 if x > 25 else 2])

    for x in range(16, 31):
        put(values, x, top, CRUST[3 if x < 24 else 2])
        put(values, x, top + 1, CRUST[2 if x < 24 else 1])
        put(values, x, top + 2, CRUST[0])


# how much light each of the pot's tones takes, from its lit shoulder down to where it turns away
TURNS = (0.0, 0.2, 0.42, 0.66, 0.93)


def round_belly(values, profile, tones, middle=23):
    """a ball and not a post: its light sits high on the left and every tone's edge bends round it, uneven by a pixel
    as a hand would leave it; the wheel's faint rings run round with it, and its foot takes a little light back"""
    top, tall = FOOT - len(profile), len(profile)
    for row, half in enumerate(profile):
        ny = (row - tall * 0.42) / (tall * 0.62)
        for x in range(int(np.ceil(middle - half)), int(np.floor(middle + half)) + 1):
            nx = (x - middle) / (half + 0.6)
            facing = max(0, 1 - nx * nx - ny * ny * 0.6) ** 0.5
            lit = facing * 0.62 - nx * 0.56 - ny * 0.42 + 0.04 * ((x * 3 + row * 7) % 5 - 2) / 2
            step = sum(lit > edge for edge in TURNS)
            ring_row = row - round(1.6 * (1 - nx * nx))
            if ring_row == 13 and 1 < step < 5 and x % 7 > 1:
                step -= 1

            if row > tall - 4 and nx > 0.35:
                step = max(step, 1)

            put(values, x, top + row, tones[step])


# where the resin ran on down the belly, row by row under the rim: the first row, then how far each goes aside
RUNS = [(19, 7, [0, 0, 0, 0, 0, 1, 1, 1, 1]), (28, 7, [0, 0, 1, 1, 1])]
# where the wall is chipped, from its upper left corner: `p` the pale broken edge, `d` the raw hollow
CHIPS = [((13, 14), ['pp', '.d']), ((27, 15), ['pp.', 'ddp'])]


def worn(values, top):
    for x, first, aside in RUNS:
        for i, over in enumerate(aside):
            last = i == len(aside) - 1
            put(values, x + over, top + first + i, CRUST[(3 if last else 2) - (x > 23)])
            put(values, x + over + 1, top + first + i, CRUST[0] if last or i > 3 else CRUST[1])

        # the bead at its end throws a little shade
        put(values, x + aside[-1], top + first + len(aside), UMBER[1])

    for (left, first), marks in CHIPS:
        for row, line in enumerate(marks):
            for x, mark in enumerate(line):
                if mark != '.':
                    put(values, left + x, top + first + row, UMBER[5 if mark == 'p' else 1])


def pot():
    values = np.zeros((TALL, WIDE, 4))
    top = FOOT - len(POT)
    round_belly(values, POT, UMBER)
    crust(values, top)
    worn(values, top)

    return finished(values)


def shard(values, x, y, rows, tones):
    """one piece of the wall on the ground, its broken edge pale"""
    for row, (left, right) in enumerate(rows):
        for dx in range(left, right + 1):
            put(values, x + dx, y + row, tones[5 if row == 0 or dx == left else 2 if dx > right - 2 else 4 if row < 2 else 3])


def smashed(profile, tones, tear, wall=vessel):
    """its foot still stands, torn down to the right; the far wall is dark over the tear"""
    values = np.zeros((TALL, WIDE, 4))
    middle, top = 19, FOOT - len(profile)
    standing = values.copy()
    wall(standing, profile, tones, middle)
    for x in range(WIDE):
        torn = top + tear[min(len(tear) - 1, max(0, x - 6))]
        for y in range(torn, TALL):
            values[y, x] = standing[y, x]

        for y in range(torn - 3, torn):
            if 0 <= y < TALL and standing[y, x, 3] and 8 < x < 31:
                put(values, x, y, DARK if y > torn - 3 else tones[1])

        if standing[min(TALL - 1, torn), x, 3]:
            put(values, x, torn, tones[5 if x < 20 else 4])

    return values


def broken_jar():
    values = smashed(JAR, CLAY, [13, 12, 12, 13, 12, 13, 15, 14, 15, 16, 15, 17, 18, 17, 18, 19, 18, 19, 20, 20, 21, 21])
    shard(values, 31, FOOT - 5, [(2, 6), (1, 8), (0, 9), (0, 9), (1, 8)], CLAY)
    shard(values, 41, FOOT - 3, [(1, 3), (0, 4), (0, 4)], CLAY)
    shard(values, 3, FOOT - 3, [(1, 4), (0, 5), (1, 5)], CLAY)

    return finished(values)


def broken_pot():
    values = smashed(POT, UMBER, [9, 9, 8, 9, 10, 9, 10, 11, 10, 12, 11, 12, 13, 12, 13, 14, 14, 15, 14, 15, 16, 16, 16, 17], round_belly)
    # the lump of resin that was in it
    for row, (left, right) in enumerate([(29, 33), (27, 36), (26, 38), (25, 40), (24, 41)]):
        for x in range(left, right + 1):
            put(values, x, FOOT - 5 + row, CRUST[3 if row < 2 and x < 33 else 2 if x < 35 and row < 4 else 1 if x < 39 else 0])

    shard(values, 41, FOOT - 4, [(1, 3), (0, 4), (0, 5), (0, 4)], UMBER)

    return finished(values)


def plank(values, box, tone, upright=False):
    """one board: its lit arris, its grain in a few short dashes, its shade on the far side"""
    left, top, wide, tall = box
    for y in range(tall):
        for x in range(wide):
            first, last = (x == 0, x == wide - 1) if upright else (y == 0, y == tall - 1)
            along, across = (y, x) if upright else (x, y)
            grain = -1 if (along * 5 + across * 11 + left * 3) % 17 < 3 and not first else 0
            step = tone + (1 if first else -1 if last else grain)
            put(values, left + x, top + y, WOOD[int(np.clip(step, 0, 5))])


def crate():
    values = np.zeros((TALL, WIDE, 4))
    left, top = 10, FOOT - 25
    values[top + 3:FOOT - 3, left + 3:left + 24] = (*WOOD[0], 255)
    for i in range(5):
        plank(values, (left + 3 + i * 4 + i // 3, top + 3, 4, 19), 3 - (i > 2) - (i > 3), upright=True)

    # one brace corner to corner, over the boards
    for i in range(18):
        x = left + 4 + i
        for thick, tone in enumerate((5, 4, 3, 1)):
            put(values, x, FOOT - 6 - i + thick, WOOD[max(0, tone - (i > 11))])

    plank(values, (left, top, 27, 4), 4)
    plank(values, (left, FOOT - 4, 27, 4), 3)
    plank(values, (left, top + 4, 4, 17), 4, upright=True)
    plank(values, (left + 23, top + 4, 4, 17), 2, upright=True)
    for y in range(top, FOOT):
        put(values, left + 26, y, WOOD[1 if y < top + 4 else 0])

    for x, y in ((1, 1), (25, 1), (1, 22), (25, 22)):
        put(values, left + x, top + y + 1, DARK)

    lashed(values, (left, top), FOOT)

    return finished(values)


def broken_crate():
    values = np.zeros((TALL, WIDE, 4))
    # the corner that still stands, splintered, and its boards fallen across one another
    plank(values, (8, FOOT - 15, 4, 15), 4, upright=True)
    for x, y in ((8, 15), (10, 15), (11, 14)):
        values[FOOT - y, x] = 0

    for i, tall in enumerate((11, 9, 12, 7, 8, 4, 5)):
        plank(values, (12 + i * 2, FOOT - tall, 2, tall), 3 - i // 3, upright=True)

    plank(values, (9, FOOT - 4, 31, 4), 3)
    plank(values, (21, FOOT - 8, 21, 4), 4)
    for i in range(16):
        for thick, tone in enumerate((5, 4, 3, 1)):
            put(values, 24 + i, FOOT - 9 - i // 3 + thick - 3, WOOD[tone])

    plank(values, (4, FOOT - 3, 6, 3), 4)

    return finished(values)


def finished(values):
    outlined(values)
    solid = np.flatnonzero((values[FOOT - 1, :, 3] > 200))
    grounded(values, solid[0], solid[-1] - 2)

    return eased(values, INK)


DRAWN = {'jar': (jar, broken_jar), 'crate': (crate, broken_crate), 'pot': (pot, broken_pot)}


def frames(kind):
    return [Image.fromarray(np.clip(one(), 0, 255).round().astype(np.uint8), 'RGBA') for one in DRAWN[kind]]


if __name__ == '__main__':
    from sp_art import GAME

    FILE = GAME / 'sprites/lake/sambor-prei-kuk-breakables.png'
    SHEET = Image.open(FILE).convert('RGBA')
    for KIND, INDEX in FIRST.items():
        for STEP, PICTURE in enumerate(frames(KIND)):
            SHEET.paste(PICTURE, ((INDEX + STEP) * WIDE, 0))
    SHEET.save(FILE, optimize=True)
