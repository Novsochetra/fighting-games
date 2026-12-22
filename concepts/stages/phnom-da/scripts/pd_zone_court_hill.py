"""The hill on the plain far under the court: one rounded, wooded rise with a small ruined tower and a
few sugar palms on it, all of it no more than a breath darker than the gold air it stands in; the
clouds lie round its foot."""
import random

import numpy as np

# dark to light; the first is the shade between two crowns, the last their edge in the low sun
AIRED = ((164, 148, 104), (176, 159, 111), (188, 170, 118), (200, 181, 127), (222, 200, 143))
PALM = ((158, 142, 100), (196, 176, 124))
TOWER = ('....e....', '...eec...', '...ecb...', '..eecbb..', '..edcbb..', '..eecbbb.', '.eedccbb.', '.edccbbb.',
         '.eeccbbb.', '.edccbbbb', '.edcabbbb', 'eedcabbbb', 'edccabbbb')
TONES = {'a': (146, 122, 98), 'b': (166, 140, 106), 'c': (186, 158, 116), 'd': (210, 180, 130), 'e': (240, 212, 152)}
# the picture's rows and columns: the hill's foot, its middle and its reach to each side, how high
FOOT, MIDDLE, REACH, HIGH = 114, 174, 58, 17


def crest(x):
    """How high the hill stands over its foot at a column: round on top, long at its feet."""
    away = min(1.0, abs(x - MIDDLE) / REACH)

    return HIGH * (np.cos(away * np.pi) * 0.5 + 0.5) ** 0.85


def crowns(rng):
    """Tree crowns from the back of the hill to its front: their middle and how wide and tall."""
    found = []
    for down in np.arange(0, 1.01, 0.17):
        x = MIDDLE - REACH - 6 + rng.randint(0, 6)
        while x < MIDDLE + REACH + 6:
            top = FOOT - crest(x) * (1 - down) - rng.uniform(0.4, 3.2)
            found.append((x, top, rng.uniform(1.8, 4.4), rng.uniform(1.4, 2.8)))
            x += rng.randint(3, 7)

    return found


def crown(far, box, rng):
    """One of them, lit on its upper left, lost in the mist at its foot."""
    middle, top, wide, tall = box
    lift = rng.uniform(-0.8, 0.6)
    for y in range(int(top - tall), min(FOOT, int(top + tall * 2.4)) + 1):
        for x in range(int(middle - wide), int(middle + wide) + 1):
            across, down = (x - middle) / wide, (y - top) / tall
            if across ** 2 + min(down, 0) ** 2 > 1 + rng.uniform(-0.2, 0.12) or not 0 <= y < FOOT:
                continue
            light = 2.1 - across * 0.7 - down * 1.1 + lift
            tone = np.array(AIRED[int(np.clip(round(light), 0, 4))], float)
            mist = np.clip((y - FOOT + 9) / 11, 0, 1) * 0.5
            far[y, x] = (*(tone + (np.array((236, 208, 152)) - tone) * mist), 255)


def put(far, x, y, colour):
    if 0 <= y < far.shape[0] and 0 <= x < far.shape[1]:
        far[y, x] = (*colour, 255)


def ruined_tower(far, left, foot):
    for row, line in enumerate(TOWER):
        for i, key in enumerate(line):
            if key in TONES:
                put(far, left + i, foot - len(TOWER) + row, TONES[key])


def palm(far, x, foot, tall):
    """A sugar palm over the crowns: a thin trunk and a round head, lit on its left."""
    for step in range(tall):
        put(far, x, foot - step, PALM[0])
    for row, (left, right) in enumerate(((-1, 1), (-2, 2), (-2, 2), (-1, 1))):
        for i in range(left, right + 1):
            if (i + row) % 4 != 3 or row in (1, 2):
                put(far, x + i, foot - tall - 3 + row, PALM[1 if i < 0 else 0])


def hill(far, seed=6):
    rng = random.Random(seed)
    ruined_tower(far, MIDDLE - 1, FOOT - HIGH - 1)
    for one in crowns(rng):
        crown(far, one, rng)
    for x, tall in ((146, 7), (151, 5), (188, 5)):
        palm(far, x, round(FOOT - crest(x)) - 1, tall)
