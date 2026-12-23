"""The raiders' ferry stage in the causeway's own picture: one long floor of new boards from the old landing's head out
over the water, on posts, lashed to a trunk at the stone, and round joists under it that lie in the shade."""
import numpy as np

from bm_scene_causeway_block import lay
from bm_scene_causeway_growth import ROW, COLUMN

# the end of a log as one looks at it: its bark, its rings, its heart, by how light each pixel is
LOG = np.array([
    [np.nan, 1.4, 2.4, 2.4, 1.6, np.nan],
    [1.6, 3.8, 4.4, 3.8, 3.2, 0.8],
    [2.4, 4.4, 3.0, 2.2, 3.4, 0.8],
    [2.2, 4.0, 2.4, 3.4, 2.8, 0.8],
    [1.2, 3.2, 3.2, 2.8, 2.0, 0.6],
    [np.nan, 0.8, 0.8, 0.8, 0.6, np.nan],
])
SHADE = 1.1
# where its boards begin, over the edge of the landing's stone
LEFT = 957


def floor(sheet, left, right, row, seed, tall=7):
    """Boards laid end to end, the light along their upper edge in one line from end to end."""
    random = np.random.default_rng(seed)
    grain = random.uniform(-0.5, 0.5, (tall, right - left))
    face = np.array([6, 5, 3.6, 3.4, 3.2, 2.6, 0.6])[:tall, None] + np.zeros((tall, right - left))
    for y in range(2, tall - 1):
        # streaks as long as a hand, never specks
        streak = np.repeat(grain[y, ::7], 7)[:right - left]
        face[y] += np.where(streak > 0.28, 0.9, np.where(streak < -0.3, -0.8, 0))

    lay(sheet, face, (left, row), 'new_timber')
    at = left + int(random.integers(17, 30))
    while at < right - 9:
        lay(sheet, np.full((tall - 2, 1), 0.8), (at, row + 2), 'new_timber')
        for nail in (at - 3, at + 3):
            lay(sheet, np.array([[1.2]]), (nail, row + 3), 'new_timber')

        at += int(random.integers(21, 38))


def baulk(sheet, left, right, row, tone=3.0):
    """One baulk from its side, six rows deep."""
    wide = right - left
    face = np.array([tone + 1.3, tone + 0.4, tone, tone - 0.3, tone - 1, 0.5])[:, None] + np.zeros((6, wide))
    face[1:5, 0], face[:5, -1] = tone + 0.9, 0.7
    face[2, 3:max(4, wide // 2)] -= 0.8
    lay(sheet, face, (left, row), 'new_timber')


def logs(sheet, lefts, row, shade=0.0):
    for left in lefts:
        lay(sheet, LOG - shade, (left, row), 'new_timber')


def end_grain(sheet, x, row, tone):
    """A squared end: rings round a heart that lies off its middle, a crack to its corner."""
    face = np.array([[1, 1, 0, 0, 1, 0], [1, 0, -1, -1, 0, 0], [0, -1, 0.6, -1, 0, -1], [0, -1, -1, 0, -0.4, -1], [0, 0, 0, -0.6, -2, -1], [-1, -1, -1, -1, -1, -2]])
    lay(sheet, tone + 0.8 + face, (x - 1, row), 'new_timber')
    lay(sheet, np.full((6, 1), 0.5), (x - 2, row), 'new_timber')


def stage(sheet):
    """The floor over the water, on joists, on posts."""
    left, right = COLUMN(LEFT), COLUMN(1156)
    lay(sheet, np.repeat(np.array([[0.7], [1.2], [0.6]]), right - left, 1), (left, ROW(0) + 7), 'new_timber')
    for i, x in enumerate(range(1008, 1150, 13)):
        logs(sheet, [COLUMN(x + (i * 5) % 4)], ROW(0) + 7, SHADE if i % 3 else SHADE + 0.5)

    # the last two stand where the crossing's own water breaks round them (NEAR_PILES in bm_scene_crossing_landing.py)
    for x in (984, 1010, 1034, 1066, 1093, 1120, 1146):
        lay(sheet, np.array([[3.6, 3.4, 3, 2.6, 2.2, 1.6, 1, 0.6]]) - np.linspace(1.4, 0.4, 16)[:, None], (COLUMN(x), ROW(0) + 8), 'new_timber')

    floor(sheet, left, right, ROW(0), 9)


def landed(sheet):
    """Its end on the old landing: a baulk under the boards that sticks out from them, a round joist under that, and the
    post all of it is lashed to, down in the water before the stone, a brace from its foot to the next."""
    for step in range(17):
        lay(sheet, np.array([[4.4], [3.2], [2.2], [0.8]]), (COLUMN(974) + step, ROW(0) + 20 - step * 2 // 3), 'new_timber')

    baulk(sheet, COLUMN(LEFT - 5), COLUMN(1004), ROW(0) + 6, 2.8)
    end_grain(sheet, COLUMN(1004), ROW(0) + 6, 2.8)
    end_grain(sheet, COLUMN(LEFT - 4), ROW(0) + 6, 3.4)
    # the dark where each of them ends over the stone behind it
    for x, row, tall in ((LEFT - 1, ROW(0), 6), (LEFT - 6, ROW(0) + 6, 6)):
        lay(sheet, np.full((tall, 1), 0.3), (COLUMN(x), row), 'new_timber')

    lay(sheet, np.full((1, 6), 0.3), (COLUMN(LEFT - 5), ROW(0) + 12), 'new_timber')
    logs(sheet, [COLUMN(LEFT + 2)], ROW(0) + 12, 0.4)
    corner_post(sheet, COLUMN(964), ROW(9), 31)


def corner_post(sheet, x, row, long):
    """A whole trunk, its cut top in the sun, a rope round it and the boards and one end of that left hanging."""
    lit = np.array([3.4, 4.8, 5, 4.2, 3.6, 3, 2, 1, 0.6])
    random = np.random.default_rng(4)
    for step in range(long):
        grain = np.where(random.random(9) < 0.12, -0.8, 0)
        lay(sheet, (lit + grain - max(0, step - 16) * 0.06)[None], (x, row + step), 'new_timber')

    lay(sheet, np.array([[np.nan, 6, 6, 6, 5.4, 5, 4.4, 3, np.nan], [4.6, 5.6, 4.4, 5.6, 5, 3.6, 4, 2, 0.8]]), (x, row), 'new_timber')
    for turn in range(4):
        tones = np.array([[2.6, 4.4, 4.8, 3.4, 4.6, 3.8, 2.6, 3, 1.8, 1], [1, 2.4, 3, 2, 2.6, 2, 1.4, 1.6, 0.8, 0.6]])
        lay(sheet, np.roll(tones, turn, 1) if turn % 2 else tones, (x - (turn % 2), row + 11 + turn * 2), 'rope')

    knot = np.array([[np.nan, 4.6, 4, np.nan], [4.8, 3, 4.4, 2], [3.6, 4.4, 2.6, 1.4], [np.nan, 2.4, 1.6, np.nan]])
    lay(sheet, knot, (x + 5, row + 13), 'rope')
    for step in range(10):
        lay(sheet, np.array([[4.2 if step % 2 else 3, 1.4]]), (x + 8 + step // 5, row + 16 + step), 'rope')


def sunlit(sheet, left, right, row):
    """Where the morning comes down past the gong: the boards one step up in a patch aslant, its ends worn away, the
    rest of them a step down."""
    boards = sheet.tone[row + 1:row + 6, COLUMN(LEFT):COLUMN(1156)]
    boards -= 0.8
    for down in range(5):
        start, end = left + down, right + down * 2
        sheet.tone[row + 1 + down, start:end] += np.where(sheet.tone[row + 1 + down, start:end] < 1, 0.4, 1.7)
        for at in (start - 3 + down % 2, end + 2 - down % 2):
            sheet.tone[row + 1 + down, at:at + 2] += 0.9


def ferry_stage(sheet):
    stage(sheet)
    sunlit(sheet, COLUMN(973), COLUMN(1003), ROW(0))
    landed(sheet)
