"""Stones laid by hand for the ground of the Gallery Roofs' cold heart: each its own size, tilt and wear,
in flat clusters of tone with a broken light along its upper edge; the worn paving one walks on, and the
torn undersides where a floor ends in the air. Places are the zone's own columns and the screen's rows."""
import numpy as np
from PIL import Image

from bm_kit_matter import calmed, noise, paint, ramp

# the blocks of the floor, a step under the wall behind them; the paving, where the blue is worn off; a
# stone in ten from another quarry; what the damp has grown on; what the evening lies on; and still water
FACE = ramp('#10243a', '#18354f', '#224a69', '#306386', '#437c9d', '#669bb3', '#97c0cb', '#cde5e2')
PAVED = ramp('#13283c', '#28475c', '#436a7c', '#668a96', '#93aba6', '#bfcab6', '#e2e2c6', '#f9f5de')
ODD = ramp('#14283a', '#2b3a43', '#4b4a4a', '#6f5f4e', '#957a55', '#bb9b68', '#dcc28e', '#f3e8c0')
GROWN = ramp('#11303c', '#1d4848', '#2f624f', '#4f7a4f', '#7f9250', '#b3ab5a', '#dccb7c', '#f3e8a8')
SUN = ramp('#2a4152', '#54605c', '#8a775c', '#c09152', '#e9b957', '#fddb7c', '#fff3bc', '#fffbe0')
RAIN = ramp('#0f2b3f', '#143a50', '#1b4c65', '#26647f', '#3b7f97', '#74adb9', '#b9dcd9', '#f3fbf0')
INKS = np.stack([FACE, PAVED, ODD, GROWN, SUN, RAIN])
STONE, PAVING, OTHER, MOSSY, SUNNY, WET = range(6)
JOINT = 0.3


class Masonry:
    """A picture of stones from the column `left` and the row `top`: a tone and an ink for each pixel, none
    where there is air."""

    def __init__(self, left, top, right, bottom):
        self.left, self.top = left, top
        self.tone = np.full((bottom - top, right - left), np.nan)
        self.ink = np.zeros(self.tone.shape, int)

    def part(self, box):
        """The rows and columns of a box that lie in the picture, and how much of the box is cut off."""
        left, top, right, bottom = box
        rows = slice(max(0, top - self.top), max(0, bottom - self.top))
        columns = slice(max(0, left - self.left), max(0, right - self.left))

        return (rows, columns), (max(0, self.top - top), max(0, self.left - left))

    def put(self, box, tone, ink):
        """Tones laid into a box; where they are NaN what was there stays."""
        place, (down, across) = self.part(box)
        area = self.tone[place]
        art = tone[down:down + area.shape[0], across:across + area.shape[1]]
        there = ~np.isnan(art)
        area[there] = art[there]
        self.ink[place][there] = np.broadcast_to(ink, tone.shape)[down:down + area.shape[0], across:across + area.shape[1]][there]

    def fill(self, box, tone=JOINT):
        left, top, right, bottom = box
        self.put(box, np.full((bottom - top, right - left), float(tone)), STONE)

    def seat(self, box, tone, ink):
        """A stone and the dark of its joint on every side but its top, which has the light."""
        left, top, _, _ = box
        tall, wide = tone.shape
        there = np.pad(~np.isnan(tone), ((0, 1), (1, 1)))
        ring = np.zeros_like(there)
        ring[:, 1:] |= there[:, :-1]
        ring[:, :-1] |= there[:, 1:]
        ring[1:] |= there[:-1]
        around = left - 1, top, left + wide + 1, top + tall + 1
        self.put(around, np.where(ring & ~there, JOINT, np.nan), STONE)
        self.put(box, tone, ink)

    def picture(self):
        tones = calmed(self.tone)
        layers = np.stack([paint(tones, colours) for colours in INKS])

        return Image.fromarray(np.take_along_axis(layers, self.ink[None, ..., None], 0)[0])


def outline(size, random, torn=0):
    """Which pixels of a stone's box are stone: its corners knocked off, its top a pixel out of true, and
    broken off at one end (`torn`, -1 for its left)."""
    tall, wide = size
    y, x = np.mgrid[0:tall, 0:wide]
    lean = random.choice((-1, 0, 0, 0, 1)) if wide > 13 else 0
    there = y >= np.round(np.clip(lean * (x / wide - 0.5) + abs(lean) * 0.5, 0, 1))
    for right, foot in ((0, 0), (1, 0), (0, 1), (1, 1)):
        cut = int(random.choice((1, 1, 2, 3 + (min(size) > 9)))) if min(size) > 6 else 1
        there &= np.abs(x - right * (wide - 1)) + np.abs(y - foot * (tall - 1)) * random.uniform(0.7, 1.4) >= cut

    if torn:
        bite = np.interp(np.arange(tall), np.linspace(0, tall, 4), random.uniform(0, 5, 4)).round()
        there &= (x if torn < 0 else wide - 1 - x) >= bite[:, None]

    return there


def stone(size, base, random, torn=0):
    """One block's tones. Its light is a thin run or two along its top and the upper half of its left; its
    face two or three flat patches, longer than they are tall; its foot and its right a step down."""
    tall, wide = size
    there = outline(size, random, torn)
    y, x = np.mgrid[0:tall, 0:wide]
    field = noise((max(wide, 24), max(tall, 24)), (9, 4), int(random.integers(1 << 20)))[:tall, :wide]
    fine = noise((max(wide, 24), max(tall, 24)), (4, 2), int(random.integers(1 << 20)))[:tall, :wide]
    face = base + 0.2 + np.select([field + fine * 0.4 > 0.4, field + fine * 0.4 < -0.5], [0.9, -0.9], 0.0)
    face = face - (y > tall * 0.7) * 0.55 - (x > wide - 1 - max(1, wide // 9)) * 0.7

    above = np.pad(there, ((1, 0), (0, 0)))[:-1]
    beside = np.pad(there, ((0, 0), (1, 0)))[:, :-1]
    whole = noise((max(wide, 24), 24), (7, 24), int(random.integers(1 << 20)))[0, :wide] > -0.25
    face = np.where(~beside & (y < tall * random.uniform(0.4, 0.8)), face + 1.1, face)
    face = np.where(~above, face + np.where(whole, 2.6, 0.9), face)
    second = above & ~np.pad(there, ((2, 0), (0, 0)))[:-2]
    face = np.where(second & whole & (x % 5 > 0), face + 0.7, face)
    worn(face, random)
    if tall > 12 and wide > 18:
        broken_face(face, random)

    return np.where(there, np.maximum(face, 0.7), np.nan)


def worn(face, random):
    """What a block has had to bear: a crack from its top, or a few pits with a lit lower lip."""
    tall, wide = face.shape
    if wide > 15 and tall > 8 and random.random() < 0.34:
        at, lean = wide * random.uniform(0.25, 0.75), random.uniform(-0.5, 0.5)
        for row in range(int(tall * random.uniform(0.5, 1))):
            column = int(np.clip(at + lean * row + np.sin(row * 1.1), 1, wide - 2))
            face[row, column] = 0.4
            face[row, column + 1] += 0.7
    elif wide > 9 and tall > 7 and random.random() < 0.5:
        for _ in range(int(random.integers(1, 4))):
            row, column = int(random.integers(3, tall - 2)), int(random.integers(2, wide - 3))
            face[row, column:column + int(random.integers(1, 3))] -= 1.6
            face[row + 1, column] += 0.6


def broken_face(face, random):
    """A great stone does not stay one plain: a seam of its bed runs across it, and under that a corner has
    split off, its edge in the light."""
    tall, wide = face.shape
    seam, step = int(tall * random.uniform(0.4, 0.6)), int(random.integers(4, wide - 4))
    for column in range(1, wide - 1):
        row = seam + (column > step) + (column > step + 5)
        if (column * 7 + seam) % 11 > 2:
            face[row, column] -= 1.5
            face[row + 1, column] += 0.6

    turned = random.random() < 0.5
    reach = int(random.integers(6, min(wide, 15) - 2))
    for down in range(reach * 2 // 3):
        row, far = tall - 2 - down, reach - down * 3 // 2
        span = slice(1, 1 + far) if turned else slice(wide - 1 - far, wide - 1)
        face[row, span] -= 1.1
        face[row, far if turned else wide - 1 - far] += 1.6
