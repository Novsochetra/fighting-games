"""How the moat answers the raft that goes on it, three frames each: its foam, its wake, the lap along
its canes, the honey of its deck under it, and the end of the sun's road before it."""
import numpy as np

from bm_inks import NEW_TIMBER, in_light
from bm_scene_crossing_parts import WATERS
from bm_scene_crossing_sparkle import drawn

# the raft's length, and how much of it its bow's foam lies along
RAFT, BOW = 148, 48


def bow(frame):
    """What its leading end pushes aside: a lip of white at the end of the canes, and dashes torn off it that
    run back along them, thinner and duller the further they have come."""
    marks = [(1, BOW - 9 + frame, BOW - 5, WATERS[7]), (2, BOW - 11, BOW - 6 + frame, WATERS[6]), (4, BOW - 8 - frame, BOW - 1, WATERS[7]),
             (5, BOW - 5, BOW - 2 + frame, WATERS[1]), (6, BOW - 7 + frame * 2, BOW - 1, WATERS[5])]
    for number in range(4):
        x = BOW - 12 - number * 9 - frame * 3
        long = (6, 5, 4, 2)[number]
        marks.append((4 + number % 2, x - long, x, WATERS[(7, 6, 6, 5)[number]]))
        marks.append((6 + number % 2, x - long + 3, x + 2, WATERS[(5, 4, 4, 3)[number]]))

    return drawn((BOW, 9), marks)


def lap(frame, seed=5):
    """The water's edge along the lower cane, never one ruled line: low swells climb over its foot here and there and
    leave it dark between them, a broken white line on their backs, slipping by."""
    random = np.random.default_rng(seed)
    marks = []
    for number, x in enumerate(range(4, RAFT - 8, 19)):
        left, long = x + (number * 7) % 9 + (0, 1, 1)[frame], 7 + (number * 5) % 6
        marks += [(0, left, left + long, WATERS[2]), (1, left - 2, left + long + 2, WATERS[2 if number % 2 else 1]),
                  (0, left + 1, left + long - 2, WATERS[6 if number % 3 else 7])]
        marks.append((2, left + long + 1, left + long + 8, WATERS[0]))

    x = -frame * 3
    while x < RAFT + 6:
        long, gap = int(random.integers(4, 13)), int(random.integers(3, 8))
        marks.append((int(random.uniform() < 0.35), x, x + long, WATERS[7 if random.uniform() < 0.6 else 6]))
        marks.append((2, x + 2, x + long + 4, WATERS[1]))
        if random.uniform() < 0.4:
            marks.append((3, x + 5, x + long, WATERS[3]))

        x += long + gap

    return drawn((RAFT + 6, 4), marks)


def wake(frame, wide=126, tall=20):
    """The water it leaves behind: torn white where it closes after the stern, then glints that open out to
    both sides and go dull. They stay where they are while the raft goes on: a step back on every frame,
    the next in its place on the last."""
    random = np.random.default_rng(11)
    middle, apart = 9, 18
    marks = []
    for row in range(tall - 1):
        away, x = abs(row - middle), wide - int(random.integers(0, apart)) - frame * apart // 3
        while x > 0:
            gone = wide - x
            if gone * 0.055 - 2.6 < away < 2.4 + gone * 0.075:
                long = round((13 - row % 3 * 2) * (1 - gone / wide * 0.75))
                tone = 7 if gone < 26 else 6 if gone < 58 else 5 if gone < 88 else 4
                marks.append((row, x - long, x, WATERS[tone]))
                marks.append((row + 1, x - long + 2, x + 1, WATERS[1]))

            x -= apart

    # a light stroke is never put out by the shade of the one over it
    marks.sort(key=lambda mark: mark[3][0])

    return drawn((wide, tall), marks)


def under_raft(frame, tall=10):
    """The honey of its deck and the green of its canes lie on the water in three broken bands."""
    random = np.random.default_rng(29)
    honey, dark = in_light(NEW_TIMBER, 'moat'), WATERS[1]
    half = lambda ink, step, share: ink * share + WATERS[step] * (1 - share)
    bands = ((0, 1, dark), (2, 2, half(honey[2], 2, 0.5)), (4, 2, half(honey[4], 3, 0.56)), (7, 1, half(honey[4], 3, 0.4)), (9, 1, dark))
    marks = []
    for number, (top, thick, colour) in enumerate(bands):
        for row in range(top, top + thick):
            x = 4 + number * 3 + int(random.integers(0, 8))
            while x < RAFT - 6 - number * 3:
                long = int(random.uniform(8, 26) * (1 - number * 0.13))
                slip = round(1.3 * np.sin(frame * 2 * np.pi / 3 + row * 1.7))
                marks.append((row, x + slip, x + long + slip, colour))
                x += long + int(random.integers(3, 9 + number * 5))

    return drawn((RAFT, tall), marks)


def gold(frame, seed=71):
    """The end of the sun's road, close under the viewer's feet."""
    random = np.random.default_rng(seed)
    marks = []
    for row in range(1, 9):
        for i in range(3):
            x, long = int(random.normal(74, 36)), int(random.uniform(6, 20))
            if (row + i + frame) % 3:
                marks.append((row, x + frame, x + long + frame, WATERS[(5, 6, 4)[i]]))

    return drawn((150, 10), marks)


RAFT_FRAMES = {'bow': bow, 'lap': lap, 'wake': wake, 'under': under_raft, 'gold': gold}
