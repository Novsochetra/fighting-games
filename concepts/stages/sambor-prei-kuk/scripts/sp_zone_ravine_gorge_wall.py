"""The shaded wall at the end of the Ravine's gorge and the near rim beside it (`sp_zone_ravine_gorge.py`), touched up by
hand in the finished picture's own tones: a flat blue sheet with upright strokes over level pale ones read as a
waterfall and its pool, and the rim ended in a line as straight as a ruler.
"""
import numpy as np

# the column the first length's rim ends on, and the tones its wall is laid in
RIM = 380
LIT, PALE, BLUE, DEEP, WARM = (221, 189, 157), (232, 220, 188), (123, 167, 180), (105, 148, 165), (173, 153, 119)
ROCK, SHADE, EDGE = (71, 90, 99), (54, 74, 85), (208, 140, 81)
BUSH = [(84, 88, 80), (118, 119, 103), (147, 138, 113), (173, 153, 119)]
AQUA = np.array([169, 208, 211], float)
# what lies before the wall, from the first row of its scree to the last of the plain
FLOOR = (83, 108)
SCREE = [(191, 176, 150), (221, 189, 157), (206, 206, 186)]
# the wall's rows and columns, its beds: the row each starts on, and past which column it lies a step lower
WALL, WIDE = (56, 90), 44
STEPS = [(56, 17), (65, 28), (78, 12)]
# a bed's face: turned to the sky, its own, and a cleft; its lip is in what light there is
FACES = np.array([(136, 178, 188), BLUE, DEEP, (88, 128, 146)], float)
LEDGE, CLEFT = (206, 206, 186), (78, 108, 124)
CRACK = [(23, 58, 9), (20, 67, 12), (24, 80, 6)]
# the rim's end, bed by bed: (first row, last row, columns it goes out over the line, or in from it)
BEDS = [(69, 72, -4), (73, 77, 0), (78, 83, 5), (84, 88, 2), (89, 95, -3), (96, 99, 3)]


def near(values, tone, reach=10):
    return np.abs(values[..., :3] - np.array(tone, float)).max(axis=2) < reach


def scree(values, rim):
    """the wall's foot goes under its own fallen rock: slopes of it, and no still water before them"""
    chance = np.random.default_rng(rim)
    top, foot = FLOOR
    here = values[top:foot, rim - 56:rim]
    wet = near(here, AQUA) | near(here, BLUE) | near(here, DEEP)
    rows, columns = np.indices(wet.shape)

    # three fans of it lean on the wall
    heap = np.min([np.abs(columns - middle) * 0.42 + first for middle, first in ((22, 5), (37, 2), (51, 4))], axis=0)
    heap = np.floor(heap + chance.integers(0, 2, wet.shape[1])[None])
    fans = wet & (rows >= heap)
    lit = (columns * 2 + rows * 3 + chance.integers(0, 4, wet.shape[0])[:, None]) % 23 < 9
    here[fans, :3] = np.array(SCREE, float)[np.where(rows == heap, 2, np.where(lit, 1, 0))][fans]
    # a boulder or two on the slope
    for left, down, wide in ((18, 10, 5), (41, 8, 4), (31, 13, 3)):
        here[down, left:left + wide, :3] = PALE
        here[down + 1:down + 3, left:left + wide, :3] = WARM
        here[down + 1:down + 3, left + wide - 1, :3] = DEEP


def bed(chance, tall):
    """for each column: which of its faces it has, how deep the cleft there goes, and how far its lip is worn down"""
    faces, clefts, worn, x = np.ones(WIDE, int), np.zeros(WIDE, int), np.zeros(WIDE, int), 0
    while x < WIDE:
        wide = int(chance.integers(4, 11))
        faces[x:x + wide] = chance.choice([one for one in (0, 1, 1, 2) if one != faces[x - 1]])
        worn[x:x + wide] = chance.integers(-1, 2)
        if chance.random() < 0.6:
            clefts[x:x + int(chance.choice((1, 2)))] = int(chance.integers(3, max(4, tall - 1)))

        x += wide

    return faces, clefts, worn


def face_tone(face, down, cleft):
    """a buttress that looks up to the sky has a broad lip, the next a thin one, one turned away none"""
    if face < 2 and down < 2 - face:
        return PALE if face == 0 and down == 0 else LEDGE

    return FACES[3 if down < cleft + 2 and cleft or down == 2 else face]


def ledges(values, rim):
    """bed on bed, each with its own buttresses"""
    chance = np.random.default_rng(27)
    before = values[..., :3].copy()
    wall = near(before, BLUE) | near(before, DEEP)
    for (first, drops), (last, _) in zip(STEPS, [*STEPS[1:], (WALL[1], 0)]):
        faces, clefts, worn = bed(chance, last - first)
        for x in range(WIDE):
            top = first + 2 * (x > drops) + worn[x]
            for y in range(top, last + 3):
                if wall[y, rim - WIDE + x]:
                    tone = face_tone(faces[x], y - top, clefts[x]) if first > WALL[0] else FACES[faces[x]]
                    values[y, rim - WIDE + x, :3] = tone

    for out, first, long in CRACK:
        x = rim - out
        for down in range(long):
            step = int(chance.integers(0, 2)) if down % 3 == 2 else 0
            values[first + down, x:x + step + 1, :3] = CLEFT
            x += step
            if down % 4 != 1:
                values[first + down, x + 1, :3] = WARM


def tuft(values, middle, foot, hang=False):
    """a dry bush: round and lit from the upper left on a ledge, or drooping over one"""
    for down, half in enumerate((1, 3, 4, 4, 3) if not hang else (4, 4, 3, 3, 2, 2, 1)):
        row = foot - 4 + down
        for x in range(middle - half, middle + half + 1):
            light = (middle - x) + (2 - down) * 1.4 + (x * 5 + row * 3) % 3 - 1
            if hang and down > 2 and x % 3 == 0:
                continue

            values[row, x, :3] = BUSH[int(np.clip(np.digitize(light, (-2, 0.5, 3)), 0, 3))]


def stepped(values, rim):
    """the rim's end goes out and in at each bed: its upper lips in the sun, a bush hanging off the widest"""
    for first, last, out in BEDS:
        for row in range(first, last + 1):
            if out < 0:
                # what lies behind goes on to the rock
                values[row, rim - 1:rim - out, :3] = values[row, rim - 3 + row % 2, :3]
                values[row, rim - out, :3] = SHADE
                continue

            edge = rim - out + (row == last)
            values[row, edge:rim + 3, :3] = SHADE if row > first + 2 or row == last else ROCK
            values[row, edge, :3] = SHADE
            if row == first and out > 1:
                values[row, edge:edge + 3, :3] = EDGE

    tuft(values, rim - 3, 83, hang=True)


def rocky_end(values, period):
    for rim in (RIM, RIM + period):
        scree(values, rim)
        ledges(values, rim)
        tuft(values, rim - 9, 66)
        stepped(values, rim)
