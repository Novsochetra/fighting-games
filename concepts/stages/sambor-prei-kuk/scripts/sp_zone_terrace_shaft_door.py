"""The false door of the old temple in the wall the last hoist rises along (sp_zone_terrace_shaft.py): built into the
brick to be looked at and never opened. It stands back in the wall behind two steps of brick, its left and upper
sides in the shade of them: ringed colonettes, a lintel of leaves, two leaves of stone with a raised band between
them, and a sill with somebody's lamp on it. Leaves and rings are all that is carved.
"""
import numpy as np

from sp_zone_terrace_shaft_leaf import CARVED, leaves

# how far each step of its brick frame goes in, from the wall's face to the door's own stone
STEPS_IN = 2
STEP = 4
WIDE, TALL = 88, 132
LINTEL, SILL = 19, 7
COLUMN = 9
# what the lintel is carved with, tone by tone: a string of beads, and leaves hanging side by side under it
BEADS = ['.12.', '.23.']
LEAVES = ['.11111..', '1122233.', '1212323.', '1122233.', '.12123..', '..123...', '...3....']
FLAME = [(0, 0, (255, 246, 214)), (0, -1, (255, 230, 160)), (0, -2, (250, 176, 84)), (1, 0, (250, 176, 84)), (-1, 0, (255, 206, 112))]
WAX = [(250, 236, 206), (206, 186, 156)]


class Door:
    def __init__(self, shaft, left, top):
        self.shaft, self.left, self.top = shaft, left, top
        self.lit = shaft.light(left + WIDE // 2, top + TALL // 2) * 9

    def put(self, x, y, step, kind='pale'):
        self.shaft.put(self.left + x, self.top + y, float(np.clip(self.lit + step, 0, 9)), kind)

    def shade(self, x, y, by):
        self.shaft.add(self.left + x, self.top + y, by)

    def rows(self, box, step, kind='pale'):
        x0, y0, x1, y1 = box
        for y in range(y0, y1):
            for x in range(x0, x1):
                self.put(x, y, step, kind)


def built(shaft, left, top):
    door = Door(shaft, left, top)
    for i in range(STEPS_IN):
        framed(door, i * STEP)

    inset = STEPS_IN * STEP
    inner = (inset, inset, WIDE - inset, TALL - SILL)
    leaves(door, (inner[0] + COLUMN, inner[1] + LINTEL, inner[2] - COLUMN, inner[3]))
    for x in (inner[0], inner[2] - COLUMN):
        colonette(door, x, inner[1] + LINTEL, inner[3])

    lintel(door, inner[0] - 2, inner[1], inner[2] + 2)
    depth(door, inner)
    sill(door)
    candle(door)


def framed(door, inset):
    """one step of the brick frame: its left side and top looking away from the light, its right side toward it"""
    right, foot = WIDE - inset - 1, TALL - SILL
    for y in range(inset, foot):
        joint = (y - inset) % 6 == 5
        for i in range(STEP):
            door.put(inset + i, y, -3.6 - joint + i * 0.3, 'fine')
            door.put(right - i, y, 1.5 - i * 0.5 - joint * 2.2, 'fine')

        door.put(inset - 1, y, 1.4 - joint * 2, 'fine')
        door.put(right + 1, y, -0.6 - joint, 'fine')

    for x in range(inset, right + 1):
        for i in range(STEP):
            if min(x - inset, right - x) >= i:
                door.put(x, inset + i, -4.2 + i * 0.4 - ((x + inset * 3) % 11 == 0), 'fine')

        door.put(x, inset - 1, 1.6 - 2 * (x % 11 == 4), 'fine')


def lintel(door, left, top, right):
    """a long stone over the door, its scroll of leaves in a frame, its foot in its own shade"""
    for x in range(left, right):
        turn = -1.0 * (x - left) / (right - left)
        for row, step in enumerate((2.6, 1.4, -1.8)):
            door.put(x, top + row, step + turn)

        for row in range(3, LINTEL - 5):
            line = (BEADS + ['....'] + LEAVES + ['....'])[row - 3]
            door.put(x, top + row, CARVED[line[(x - left - 3) % len(line)]] + turn)

        for row, step in enumerate((2.0, 0.6, -0.8, -2.6, -4.0)):
            door.put(x, top + LINTEL - 5 + row, step + turn)

    for x, deep in ((left + 11, 4), (left + 12, 5), (left + 13, 2), (right - 4, 7), (right - 3, 9), (right - 2, 9), (right - 1, 10)):
        for row in range(deep):
            door.put(x, top + row, -2.2 if row < deep - 1 else 2.2)


def colonette(door, left, top, foot):
    """a round post, turned in rings, thickest at its three knots"""
    height = foot - top
    for y in range(top, foot):
        at = y - top
        knot = min(abs(at - share * height) for share in (0.03, 0.5, 0.97))
        ring = at % 13 in (5, 7) or knot < 5 and at % 2 == 0
        reach = 4 if knot < 5 else 3
        for i in range(-reach, reach + 1):
            across = (i + reach) / (2 * reach)
            step = 2.2 - across * 5.2 + (1.0 if across < 0.35 else 0) - (1.8 if at % 13 == 6 else 0) + (0.7 if ring else 0)
            door.put(left + COLUMN // 2 + i, y, step)

        for i in (-reach - 1, reach + 1):
            if 0 <= COLUMN // 2 + i < COLUMN:
                door.put(left + COLUMN // 2 + i, y, -4.6)


def depth(door, inner):
    """what stands in front keeps the light off: a slant of shade down its left side and under its lintel"""
    left, top, right, foot = inner
    for y in range(top, foot):
        for x in range(left, right):
            under = y - top - LINTEL
            by = 0.0
            if x - left < 13 - (y - top) * 0.02:
                by -= 1.3

            if 0 <= under < 9 + (x - left) * 0.16:
                by -= 1.7

            if by:
                door.shade(x, y, by)


def sill(door):
    """a worn step of stone standing out of the wall, lit along its top, its shade on the brick under it"""
    top = TALL - SILL
    for row, (out, step) in enumerate(((3, 3.2), (4, 2.2), (4, 0.4), (4, -1.4), (2, -3.2), (3, 0.2), (3, -2.8))):
        for x in range(-out, WIDE + out):
            worn = 1.2 if row == 0 and 34 < x < 56 else 0
            joint = x in (24, 63) and row > 0
            door.put(x, top + row, step - worn - joint * 2.6 - 1.4 * (x / WIDE) ** 2)

    for x in range(1, WIDE + 7):
        for row in range(4):
            door.shade(x, TALL + row, -2.6 + row * 0.5)


def candle(door):
    x, foot = WIDE // 2 - 13, TALL - SILL - 1
    for dx, tall in ((-4, 2), (0, 4), (4, 3)):
        for row in range(tall):
            door.shaft.paint(door.left + x + dx, door.top + foot - row, WAX[0])
            door.shaft.paint(door.left + x + dx + 1, door.top + foot - row, WAX[1])

        for fx, fy, tone in FLAME:
            if dx == 0 or fx == 0:
                door.shaft.paint(door.left + x + dx + fx, door.top + foot - tall + fy, tone)

    for y in range(-26, 3):
        for column in range(-24, 25):
            far = np.hypot(column, (y + 5) * 1.15)
            if far < 23:
                door.shade(x + column, foot + y, 1.7 if far < 8 else 1.1 if far < 15 else 0.6)
