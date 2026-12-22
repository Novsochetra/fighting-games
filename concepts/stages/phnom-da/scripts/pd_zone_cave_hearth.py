"""The two flames the raiders live by in the Cave: the fire of the camp, on three hearth stones with a pot hung over
it from a bent stick, and the clay oil lamp by the squeeze, on a stone that stands out of the wall."""
import numpy as np

from pd_dress_hill_fire import burning, painted_flames
from pd_hill_kit import picture_of, rgba
from pd_kit_matter import ramp
from pd_zone_cave_masses import stones, turned

STONE = ramp('#2b211d', '#4a3a30', '#6d5645', '#93765c', '#bd9a74')
STICK = ramp('#1e1512', '#3f2b1f', '#644630', '#8c6644')
IRON = ramp('#0e0d10', '#1c1a1e', '#302c2f', '#4c4543', '#7b6a58')
EMBER = ('#7a2a16', '#d2602a', '#ffb950')
FLAME = ramp('#c8541f', '#ffa53a', '#fff0b4')

WIDE, TALL, ROOM = 40, 16, 27
# each hearth stone: (middle, foot, half its width, height), the two behind first
STONES = [(11, 13, 4.4, 6), (30, 13, 4.4, 6), (20.5, 15, 4.6, 4)]
# the bent stick the pot hangs from, by the picture's rows from its foot
BENT = [(42, 3), (30, 4), (18, 5), (9, 8), (4, 12), (2, 17), (2, 21)]


def line(pixels, start, end, colours):
    (x0, y0), (x1, y1) = start, end
    steps = max(abs(x1 - x0), abs(y1 - y0))
    for i in range(steps + 1):
        x, y = round(x0 + (x1 - x0) * i / steps), round(y0 + (y1 - y0) * i / steps)
        pixels[y, x] = (*colours[1], 255)
        if y + 1 < len(pixels):
            pixels[y + 1, x] = (*colours[0], 255)

    return pixels


def hearth():
    """Stones lit on the side the fire is, two crossed sticks and their embers between them."""
    pixels = np.zeros((TALL, WIDE, 4))
    line(pixels, (8, 13), (27, 6), STICK[1:3])
    line(pixels, (33, 13), (14, 6), STICK[1:3])
    for x, y, tone in ((17, 11, 1), (19, 10, 2), (21, 11, 2), (23, 11, 1), (18, 12, 0), (22, 12, 0), (20, 12, 1), (25, 11, 0)):
        pixels[y, x] = (*ramp(*EMBER)[tone], 255)
    for middle, foot, half, tall in STONES:
        for up in range(tall):
            wide = half * (1 - (max(up - 1, 0) / tall) ** 2.2) ** 0.5
            for x in range(int(np.ceil(middle - wide)), int(np.floor(middle + wide)) + 1):
                toward = (20.5 - middle) / 9 * (x - middle) / half
                tone = 1.6 + toward * 1.4 + 1.2 * (up >= tall - 2) - 1.2 * (up == 0) - 1.3 * (abs(x - middle) > wide - 1)
                pixels[foot - up, x] = (*STONE[int(np.clip(round(tone), 0, 4))], 255)

    return picture_of(pixels)


def pot(pixels, middle, top):
    """Black with soot, its belly red from the fire under it."""
    for row, half in enumerate((3, 4, 3, 4, 5, 5, 5, 4, 2)):
        for x in range(-half, half + 1):
            tone = 2.4 - abs(x + 1) * 0.45 + (row < 2) * 0.8
            colour = IRON[int(np.clip(round(tone), 0, 4))]
            pixels[top + row, middle + x] = (*(ramp('#6a3018', '#b0562a')[int(abs(x) < 3)] if row > 6 else colour), 255)

    return pixels


def fire(frame):
    pixels = rgba(burning(hearth(), [(20, 11)], painted_flames(4, 20), ROOM, behind=True)[frame]).astype(float)
    rows, columns = zip(*BENT)
    for y in range(BENT[-1][0], BENT[0][0] + 1):
        x = int(round(np.interp(y, rows[::-1], columns[::-1])))
        for step, tone in ((0, 3), (1, 1)):
            pixels[y, x + step] = (*STICK[tone], 255)
    for x in range(12, 22):
        pixels[2 - (x < 18), x] = (*STICK[3], 255)
        pixels[3 - (x < 18), x] = (*STICK[1], 255)
    for side in (0, 1, 2):
        pixels[4 + side, 20 + (frame == 2)] = (*STICK[1], 255)

    return picture_of(pot(pixels, 20, 6))


FLICKERS = [('..1..', '..1..', '.121.', '.232.', '.232.', '.131.'), ('...1.', '..11.', '.121.', '.231.', '.232.', '.131.'),
            ('.....', '..1..', '.111.', '.232.', '.232.', '.131.'), ('.1...', '.11..', '.121.', '.132.', '.232.', '.131.')]


# the stone the lamp stands on: its top's first row and its underside's, column by column, and where in the zone it is
SHELF = [(1, 2), (0, 4), (0, 5), (0, 7), (0, 8), (0, 8), (0, 7), (0, 8), (0, 10), (0, 11), (0, 11), (0, 10), (0, 7), (0, 6), (0, 6), (0, 5),
         (0, 5), (1, 4), (1, 3)]
SHELF_AT = (576, 119)
# the bowl by its rows from the rim: first and last column, its tone
BOWL = [(3, 14, 4), (4, 14, 3), (5, 13, 2), (6, 11, 1), (7, 10, 1), (6, 11, 2)]
CLAY = ramp('#2a1614', '#41241e', '#5e372a', '#7c4c36', '#a8764f')
# the wick lies in the spout, on the right; the flame stands on it
WICK, RIM = 13, 9


def lamp(frame):
    """A bowl of fired clay on a foot, drawn out to a spout, oil in it, and the flame on its lip."""
    pixels = np.zeros((26, len(SHELF), 4))
    top = RIM + len(BOWL)
    solid = np.array([[first <= row < last for first, last in SHELF] for row in range(26 - top)])
    pixels[top:] = turned(stones(*SHELF_AT, solid.shape[::-1]), solid, 1.05)
    for row, (first, last, tone) in enumerate(BOWL):
        for x in range(first, last + 1):
            pixels[RIM + row, x] = (*CLAY[max(tone - (x == first) - (x < 6 and row > 0), 0)], 255)
    pixels[RIM, 5:12] = (*CLAY[0], 255)
    for y, marks in enumerate(FLICKERS[frame]):
        for x, mark in enumerate(marks):
            if mark != '.':
                pixels[RIM - 6 + y, WICK - 2 + x] = (*FLAME[int(mark) - 1], 255)

    return picture_of(pixels)
