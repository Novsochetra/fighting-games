"""What is seen of the gorge under the Ravine's wind-cut arch (`ravine-arch-view.png`), drawn by rule: its two far
walls in the haze with the light standing between them, flat-topped mesas with a side in the sun and a side in
the shade, straight feet on their screes, a dry river that comes round between them, scrub along its near bank.
All of it in the zone's own mesa colours, a step paler than what is fought before it. No sky: the gorge's rim
stands higher than the arch's span.
"""
import numpy as np

from sp_layers_west_kit import image

WIDE, TALL, HORIZON = 128, 66, 43
# the light at the gorge's far end, from the arch's span down to the plain
LIGHT = [(0, (214, 226, 218)), (12, (222, 230, 216)), (24, (232, 232, 212)), (34, (240, 232, 206))]
GLINT = (244, 246, 234)
# a far wall in the haze, from the lip of a bed that looks up to the light down to its clefts
WALLS = np.array([
    [(206, 222, 214), (178, 204, 206), (166, 194, 200), (146, 178, 188)],
    [(246, 236, 210), (230, 216, 186), (220, 202, 172), (198, 184, 164)],
], float)
LIFT = np.array([232, 230, 210], float)
# the row each bed starts on, and how far from the wall's foot it ends in the gap
BEDS = [[(-1, 0), (13, 5), (18, 8), (34, 14)], [(-1, 0), (6, 2), (21, 9), (27, 12)]]
GAP = (66, 80)
# rows of it, and columns, that would stand over the rim to its left; the same to its right
OPEN = (16, 8, 30, 120)
# a face in the sun from its edge to its cracks, and one turned away
SUNNY = np.array([(246, 228, 190), (232, 196, 150), (218, 170, 122), (190, 138, 104)], float)
AWAY = np.array([(136, 172, 182), (112, 152, 168), (94, 134, 154), (78, 114, 136)], float)
AIR = np.array([206, 218, 212], float)
PLAIN = [(HORIZON, (232, 214, 172)), (46, (226, 198, 150)), (50, (214, 180, 130)), (55, (198, 158, 110)), (61, (176, 136, 96))]
RIVER, DRY, BANK, THREAD = (246, 236, 210), (232, 218, 184), (160, 122, 92), (132, 184, 196)
SCRUB = [(92, 96, 84), (124, 122, 92), (164, 150, 104), (202, 176, 120)]
# (first column, one past its last, its top row, the share of it in the sun, how much air before it): the farthest first
FAR = [(-4, 16, 38, 0.4, 0.62), (20, 34, 40, 0.5, 0.66), (66, 80, 39, 0.45, 0.62), (100, 140, 36, 0.35, 0.56)]
MESAS = [(85, 101, 31, 0.5, 0.3), (32, 64, 20, 0.6, 0.12)]
# the river's middle and half its width, from the horizon to the sill
BEND = [(43, 76, 1), (46, 70, 2), (49, 60, 4), (52, 56, 6), (56, 62, 9), (60, 74, 13), (66, 86, 18)]


def ragged(chance, long, reach, hold):
    out, at = [], 0
    while len(out) < long:
        out += [at] * int(chance.integers(*hold))
        at = int(np.clip(at + chance.choice((-1, 0, 1)), -reach, reach))

    return np.array(out[:long])


def bands(values, steps, foot, seed, hold):
    """flat colours one under another, each let into the one over it in short level strokes"""
    for i, (row, colour) in enumerate(steps):
        edge = row + ragged(np.random.default_rng(seed + i), WIDE, 1, hold) * (i > 0)
        rows = np.arange(TALL)[:, None]
        values[(rows >= edge[None]) & (rows < foot)] = colour


def buttresses(chance, tall):
    """for each column of a bed: how far its lip lies over or under the bed's first row, the tone of its face, and
    how deep the cleft beside it goes"""
    lips, tones, clefts = (np.zeros(WIDE, int) for _ in range(3))
    x = -int(chance.integers(0, 6))
    while x < WIDE:
        wide = int(chance.integers(4, 13))
        here = slice(max(0, x), max(0, x + wide))
        lips[here], tones[here] = chance.integers(-1, 2), chance.choice((1, 1, 2))
        if chance.random() < 0.7:
            clefts[max(0, x):max(0, x + int(chance.choice((1, 1, 2))))] = int(chance.integers(3, max(4, tall)))

        x += wide

    return lips, tones, clefts


def far_wall(values, side, seed):
    """one side of the gorge, bed on bed, the end of each a step further out into the gap"""
    chance = np.random.default_rng(seed)
    for (first, out), (last, _) in zip(BEDS[side], [*BEDS[side][1:], (HORIZON, 0)]):
        end = GAP[0] - 12 + out if side == 0 else GAP[1] + 12 - out
        ends = end + ragged(chance, last + 1, 1, (2, 5))
        lips, tones, clefts = buttresses(chance, last - first)
        for y in range(max(0, first - 1), last):
            for x in range(0, ends[y]) if side == 0 else range(ends[y], WIDE):
                down = y - first - lips[x]
                if down < 0:
                    continue

                tone = WALLS[side][0 if down == 0 else 3 if down < clefts[x] else tones[x]]
                values[y, x] = tone + (LIFT - tone) * (0.02 + 0.1 * (y > 19) + 0.16 * (y > 30))


def flutes_of(chance, wide, wall):
    """clefts down the wall, no two of a length nor a width: how dark each spot of it is"""
    dark, x = np.zeros((wall, wide), int), int(chance.integers(1, 4))
    while x < wide:
        long, across = int(chance.integers(max(2, wall // 4), wall + 1)), int(chance.choice((1, 1, 2)))
        first = 0 if chance.random() < 0.4 else wall - long
        for y in range(first, min(wall, first + long)):
            dark[y, x + (y - first) // 6:x + (y - first) // 6 + across] += 1

        x += int(chance.integers(2, 7))

    return dark


def mesa(values, box, seed):
    """its flat cap, broken at both ends, its wall in clefts straight down, and the scree it stands on"""
    left, right, top, sunny, air = box
    chance = np.random.default_rng(seed)
    tall, wide = HORIZON - top, right - left
    wall = max(2, round(tall * 0.6))
    turn = left + round(wide * sunny) + ragged(chance, tall, 2, (2, 4))
    crest = ragged(chance, wide, 1, (5, 12)) + np.array([max(0, 3 - min(x, wide - 1 - x)) for x in range(wide)])
    dark = flutes_of(chance, wide, wall)
    out = tall - wall
    for x in range(max(0, left - out), min(WIDE, right + out)):
        beyond = max(0, left - x, x - right + 1)
        first = top + wall + beyond if beyond else top + crest[x - left]
        for y in range(first, HORIZON):
            tones = SUNNY if x < turn[y - top] else AWAY
            if y >= top + wall:
                step = 1 + (y - top - wall > out * 0.5) + (y == top + wall)
            else:
                step = 0 if y == first else 1 + dark[y - top, x - left] + (y == top + wall // 3 and x % 9 > 1)

            colour = tones[min(step, 3)]
            values[y, x] = colour + (AIR - colour) * air


def river(values):
    rows = [row for row, _, _ in BEND]
    for y in range(HORIZON, TALL):
        middle = np.interp(y, rows, [at for _, at, _ in BEND])
        half = np.interp(y, rows, [wide for _, _, wide in BEND])
        left, right = round(middle - half + (y % 3 == 0)), round(middle + half - (y % 4 == 0))
        values[y, max(0, left):right + 1] = DRY
        values[y, max(0, left + 1):max(left + 2, round(middle + half * 0.3))] = RIVER
        values[y, max(0, left - 1)] = BANK
        # what the rains left of it, close under its far bank
        thread = round(middle + half * 0.45)
        if y > 45:
            values[y, thread - 1:thread + max(1, round(half * 0.26))] = THREAD

        if y > 52 and y % 5 == 1:
            values[y, thread:thread + max(1, round(half * 0.14))] = GLINT


def bush(values, at, tones, chance):
    """a few round heads side by side, the sun on the upper left of each, its foot in its own shade"""
    x, foot, half = at
    for head in range(max(2, half // 2 + 1)):
        middle = x - half + 1 + round(head * 2 * (half - 1) / max(1, half // 2))
        reach = max(1, round(half * chance.uniform(0.38, 0.62)))
        up = foot - reach + int(chance.integers(0, 2))
        for row in range(up - reach, foot + 1):
            for column in range(middle - reach, middle + reach + 1):
                away = np.hypot(column - middle, (row - up) * 1.1 if row < up else 0)
                if away > reach or not (0 <= row < TALL and 0 <= column < WIDE) or away > reach - 1 and chance.random() < 0.3:
                    continue

                light = (up - row) + (middle - column) * 0.7 + chance.uniform(-0.8, 0.8)
                values[row, column] = tones[int(np.clip(np.digitize(light / reach, (-0.55, 0.1, 0.85)), 0, 3))]

    values[min(foot, TALL - 1), max(0, x - half):x + half + 1] = tones[0]


# the sand stays bare round columns 82 to 112: the hare sits there, and what stood behind its head it wore
BUSHES = [
    (28, 45, 3, SCRUB), (36, 46, 2, SCRUB), (118, 45, 3, SCRUB), (44, 49, 3, SCRUB), (77, 48, 3, SCRUB),
    (34, 54, 5, SCRUB), (122, 57, 6, SCRUB), (44, 60, 7, SCRUB), (24, 61, 8, SCRUB), (124, 63, 7, SCRUB),
]


def arch_view():
    values = np.zeros((TALL, WIDE, 3), float)
    bands(values, LIGHT, HORIZON, 3, (7, 19))
    far_wall(values, 0, 4)
    far_wall(values, 1, 9)
    for i, box in enumerate([*FAR, *MESAS]):
        mesa(values, box, 11 + i)

    bands(values, PLAIN, TALL, 23, (4, 13))
    river(values)
    chance = np.random.default_rng(5)
    for x, foot, half, tones in BUSHES:
        bush(values, (x, foot, half), tones, chance)

    solid = np.full((TALL, WIDE), 255.0)
    # it drifts a few columns against the arch: up here both its ends would come out over the rims beside it
    solid[:OPEN[0], :OPEN[1]] = solid[:OPEN[2], OPEN[3]:] = 0

    return image(np.dstack([values, solid]))
