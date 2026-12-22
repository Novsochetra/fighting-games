"""What stands in the water under the village: the duck house, the boat shed's back, the braces of the
tall decks, and the ragged edge under every deck."""
import numpy as np

from pd_zone_village_houses import straw_roof
from pd_zone_village_market import line
from pd_zone_village_matter import (
    BOARD, CANE, INK, STRAW, blank, boards, box, cane, glow_on, lashing, lay, letters,
)

TIMBER = [(32, 28, 32), (54, 47, 46), (80, 70, 63), (110, 98, 84), (142, 128, 107), (172, 157, 131), (200, 186, 158)]
WEED = [(24, 36, 34), (42, 56, 42), (66, 80, 52), (98, 108, 68)]
WET = [(28, 28, 30), (44, 42, 38), (62, 60, 48), (84, 80, 60), (108, 102, 76), (128, 120, 90), (146, 136, 104)]


def stilt(canvas, left, top, bottom, wide=6, wet=None):
    """A round post standing in the flood, stained green under its high-water mark (`wet`)."""
    levels = {4: (5, 4, 3, 1), 5: (4, 6, 4, 3, 1), 6: (4, 6, 5, 4, 3, 1), 8: (4, 6, 6, 5, 4, 4, 3, 1)}[wide]
    for row in range(top, bottom):
        for i, level in enumerate(levels):
            knot = 1 if (row * 7 + i * 13) % 31 < 2 else 0
            ramp = WET if wet is not None and row >= wet + (i * 5 % 4) else TIMBER
            canvas[row, left + i] = (*ramp[max(0, min(len(ramp) - 1, level - knot))], 255)
            if ramp is WET and row < wet + 9 and (row * 3 + i * 7 + left) % 5 < 2:
                canvas[row, left + i] = (*WEED[max(0, min(3, level - 2))], 255)
    box(canvas, left - 1, top, left, bottom, INK)
    box(canvas, left + wide, top, left + wide + 1, bottom, INK)


DOOR = ['..kkkkk..', '.kdddddk.', 'kdddddddk', 'kdddddddk', 'kdddddbdk', 'kdddbddbk', 'kddddddbk', 'kddbddddk',
        'ksdsdssdk', 'ksyssyssk']
DOOR_INKS = {'k': INK, 'd': (38, 28, 30), 'b': (60, 44, 40), 's': (138, 113, 79), 'y': (206, 181, 135)}


def lattice(canvas, left, top, wide, tall):
    """A bay shut with crossed split cane."""
    box(canvas, left, top, left + wide, top + tall, (38, 28, 30))
    for y in range(top, top + tall):
        for x in range(left, left + wide):
            if (x + y) % 4 == 0 or (x - y) % 4 == 0:
                canvas[y, x] = (*CANE[4 if (x + y) % 4 == 0 else 2], 255)
    box(canvas, left - 1, top, left, top + tall, INK)
    box(canvas, left + wide, top, left + wide + 1, top + tall, INK)


def ramp(canvas, start, end):
    """A plank from the door's sill down to the water, lit along its top."""
    (x0, y0), (x1, y1) = start, end
    steps = max(abs(x0 - x1), abs(y0 - y1))
    for i in range(steps + 1):
        x, y = round(x0 + (x1 - x0) * i / steps), round(y0 + (y1 - y0) * i / steps)
        for across in range(3):
            for down, colour in enumerate((TIMBER[5], TIMBER[3], TIMBER[2], INK)):
                if canvas[y + down, x + across, 3] == 0 or down == 0:
                    canvas[y + down, x + across] = (*colour, 255)


def duck_house():
    """Straw roof, a cane box: one door open on its straw, where the duck sits (`pd_zone_village_life.py`),
    and its plank down to the water, the other bay shut with lattice, so it is never a face; 34 walked
    on its ridge, with open water left on both sides of it in the gap."""
    roof, rng = straw_roof(34, 9, (7, 8), 4, 4.6)
    canvas = blank(roof.shape[1], 72)
    middle = canvas.shape[1] // 2
    for left in (middle - 12, middle + 8):
        stilt(canvas, left, 34, 72, 5, 44)
    wall = boards(rng, 32, 19, 5.2, 4, STRAW, (3, 5))
    lay(canvas, wall, middle - 16, 15)
    for row in (15 + 6, 15 + 13):
        cane(canvas, middle - 17, row, middle + 17, row + 2, 2, 9)
    lattice(canvas, middle + 3, 22, 10, 9)
    lay(canvas, letters(DOOR, DOOR_INKS), middle - 14, 23)
    box(canvas, middle - 18, 33, middle + 18, 36, TIMBER[4])
    box(canvas, middle - 18, 35, middle + 18, 36, TIMBER[2])
    box(canvas, middle - 18, 36, middle + 18, 37, INK)
    ramp(canvas, (middle - 15, 34), (1, 50))
    lay(canvas, roof, 0, 0)
    canvas[0, 5:canvas.shape[1] - 5] = (*INK, 255)
    cane(canvas, 3, 0, canvas.shape[1] - 3, 3, 3, 12)

    return canvas


PADDLE = ['.kk.', 'kllk', '.kk.', '.lk.', '.lk.', '.lk.', '.lk.', '.lk.', '.lk.', '.lk.', '.lk.', 'kllk', 'klmk', 'klmk', 'klmk', 'klmk', 'klmk', 'klmk', '.kk.']
OARS = {'k': INK, 'l': (117, 89, 68), 'm': (76, 58, 50)}


def shed_back(width=72, height=64):
    """The boat shed's back wall under the long house: gapped boards that let the grey day in, a
    lantern's bracket in its left third and the light round it, paddles on their pegs to the right and
    a long oar leant across, so nothing in it stands square in the middle."""
    rng = np.random.default_rng(31)
    wall = boards(rng, width, height, 2.6, 6)
    for x in (11, 31, 49, 63):
        wall[8:, x] = (92, 108, 114, 255)
        wall[8:, x + 1] = (*INK, 255)
    for top in (14, 40):
        box(wall, 0, top, width, top + 3, BOARD[4])
        box(wall, 0, top, width, top + 1, BOARD[5])
        box(wall, 0, top + 3, width, top + 4, INK)
    for left in (52, 60):
        lay(wall, letters(PADDLE, OARS), left, 17)
    oar(wall, (27, 62), (47, 5))
    bracket(wall, 3, 2, 22)
    glow_on(wall, (22, 27), 30, 0.62)

    return wall


def bracket(canvas, post, top, hook):
    """An arm out from a post with its brace, and the hook a lantern hangs from at `hook`."""
    for row, colour in enumerate((INK, TIMBER[5], TIMBER[3], INK)):
        box(canvas, post, top + row, hook + 2, top + row + 1, colour)
    for i in range(8):
        canvas[top + 3 + i, post + 8 - i] = (*TIMBER[3], 255)
        canvas[top + 3 + i, post + 9 - i] = (*INK, 255)
    box(canvas, hook, top + 4, hook + 1, top + 6, INK)


def oar(canvas, foot, tip):
    """A long oar leant on the wall, its blade at the foot."""
    line(canvas, tip, foot, (TIMBER[5], TIMBER[3], INK), 3)
    (x0, y0), (x1, y1) = foot, tip
    for i in range(12):
        x, y = x0 + (x1 - x0) * i // 40, y0 + (y1 - y0) * i // 40
        box(canvas, x - 2, y - 1, x + 3, y + 1, OARS['l'] if i < 10 else OARS['m'])
        canvas[y, x - 3] = (*INK, 255)
        canvas[y, x + 3] = (*INK, 255)


def brace(width, height):
    """Two thin poles crossed between two posts, lashed where they meet."""
    canvas = blank(width, height)
    for rising in (True, False):
        for x in range(width):
            share = x / (width - 1)
            y = round((1 - share if rising else share) * (height - 5))
            for down, colour in enumerate((INK, TIMBER[4 if rising else 3], TIMBER[2], INK)):
                canvas[y + down, x] = (*colour, 255)
    lashing(canvas, width // 2 - 3, height // 2 - 3, 5, 5)

    return canvas


def strut(size=15):
    """A knee brace from a post's left side up to the deck over it, its two ends cut to them."""
    canvas = blank(size, size)
    for x in range(size):
        for down, colour in enumerate((INK, TIMBER[5], TIMBER[4], TIMBER[2], INK)):
            y = size - 5 - x + down
            if 0 <= y < size:
                canvas[y, x] = (*colour, 255)

    return canvas


def fringe(width=384, height=30):
    """Under every deck: joists' ends, splintered boards in twos and threes, a rope or a hank of weed
    between them, then a rest. Row 0 lies 5 up in the beam; it wraps sideways."""
    canvas = blank(width, height)

    def dot(x, y, colour):
        if 0 <= y < height:
            canvas[y, x % width] = (*colour, 255)

    for x in range(width):
        for y in range(5 + (x // 5 % 3 == 0)):
            dot(x, y, TIMBER[1 if y < 4 else 0])
    x, last = 3, None
    rng = np.random.default_rng(404)
    while x < width - 12:
        kind = rng.choice(['joist', 'boards', 'rope', 'weed', 'rest'], p=[0.1, 0.45, 0.16, 0.15, 0.14])
        # two sawn ends side by side over a lamp read as a face
        kind = 'boards' if kind == last == 'joist' else kind
        x += PARTS[kind](dot, x, rng) + int(rng.integers(2, 6))
        last = kind
    canvas[height - 1, 40:42] = (*TIMBER[1], 255)

    return canvas


JOIST = ('..kkkk..', '.klhhmk.', 'klhmmmmk', 'khmddmsk', 'klmdkmsk', 'kmmmmmsk', '.kmsssk.', '..kkkk..')
JOIST_INKS = {'k': INK, 'l': TIMBER[5], 'h': TIMBER[6], 'm': TIMBER[4], 'd': TIMBER[3], 's': TIMBER[2]}


SQUARE = ('kkkkkk', 'khllmk', 'klmmsk', 'kmmdsk', 'kmmssk', 'kkkkkk')
SPLIT = ('kkkk.kk', 'klhmkmk', 'klmmkdk', 'kmmdksk', 'kmmmksk', '.kmmkk.', '..kk...')


def joist(dot, x, rng):
    """A joist's end under the boards: round with its rings, squared, or split along its grain."""
    form = (JOIST, SQUARE, SPLIT)[int(rng.integers(0, 3))]
    for row, columns in enumerate(form):
        for i, letter in enumerate(columns):
            if letter != '.':
                dot(x + i, row - 2, JOIST_INKS[letter])

    return len(form[0])


def splinters(dot, x, rng):
    wide = 0
    for _ in range(int(rng.integers(2, 5))):
        board, long = int(rng.integers(3, 6)), int(rng.integers(9, 27))
        own = int(rng.integers(2, 5))
        for i in range(board):
            end = long - int(rng.integers(0, 4)) - (i == 0)
            for y in range(end):
                level = own + (i == 0) - (i == board - 1) * 2 - (y > end - 6) - (y < 9) - (y < 15)
                dot(x + wide + i, y, TIMBER[max(0, level)])
            dot(x + wide + i, end, INK)
        wide += board + int(rng.integers(0, 3))

    return wide


def rope(dot, x, rng):
    long = int(rng.integers(14, 28))
    for y in range(4, long):
        dot(x + round(1.2 * np.sin(y / 5)), y, CANE[3 if y % 3 else 1])
    for y in range(long - 3, long + 1):
        dot(x + round(1.2 * np.sin(long / 5)) + 1, y, CANE[2])

    return 4


def weed(dot, x, rng):
    wide = int(rng.integers(7, 13))
    for i in range(wide):
        long = 6 + round(10 * np.sin(np.pi * (i + 0.5) / wide) * rng.uniform(0.5, 1.1))
        for y in range(4, long):
            dot(x + i, y, WEED[int(rng.integers(0, 3)) if y < long - 1 else 3])

    return wide


PARTS = {'joist': joist, 'boards': splinters, 'rope': rope, 'weed': weed, 'rest': lambda dot, x, rng: int(rng.integers(6, 13))}
