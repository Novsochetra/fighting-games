"""The columns the old causeway stood on, no two of them alike: a ringed one, a squared pier with a corner
gone, an eight-sided one, one of drums that have slipped, one a root has split, a turned one. Each is drawn
in tones of the moat's stone (`Stones`), lit from the upper left, its right gone into the shade with a
little of the water's light on its very edge."""
import numpy as np

from bm_inks import BARK, MOSS, ODD_STONE, STONE, in_light
from bm_kit_matter import noise
from bm_scene_crossing_parts import picture

INKS = dict(stone=STONE['moat'], odd=ODD_STONE['moat'], moss=MOSS['moat'], bark=in_light(BARK, 'moat'))
NAMES = tuple(INKS)
# across a round thing from its sunny edge (-1) to its far one: the tone there
ROUND = ((-1, -0.78, -0.5, -0.18, 0.12, 0.42, 0.7, 0.88, 1), (3.0, 5.0, 5.6, 4.4, 3.6, 2.9, 2.1, 1.5, 2.3))


class Stones:
    """How light every pixel is, in steps of its ink's ramp, NaN in the air."""

    def __init__(self, wide, tall):
        self.tones, self.ink = np.full((tall, wide), np.nan), np.zeros((tall, wide), int)

    def put(self, row, left, tones, ink='stone'):
        tones = np.atleast_1d(np.asarray(tones, float))
        first, last = max(0, left), min(self.tones.shape[1], left + len(tones))
        if 0 <= row < self.tones.shape[0] and first < last:
            own = tones[first - left:last - left]
            seen = ~np.isnan(own)
            self.tones[row, first:last][seen] = own[seen]
            self.ink[row, first:last][seen] = NAMES.index(ink)

    def add(self, rows, columns, amount):
        part = self.tones[rows, columns]
        part += np.where(np.isnan(part), 0, amount)

    def painted(self):
        out = np.zeros((*self.tones.shape, 3))
        for number, ramp in enumerate(INKS.values()):
            steps = np.clip(np.nan_to_num(self.tones).round().astype(int), 1, len(ramp) - 1)
            out = np.where((self.ink == number)[..., None], ramp[steps], out)

        return picture(out, ~np.isnan(self.tones))


def rounded(half, bias=0.0):
    across = (np.arange(-half, half + 1)) / max(1, half)

    return np.interp(across, *ROUND) + bias


def worn(stones, box, seed, deep=0.5, lattice=(6, 5)):
    """Weather on a face: broad quiet patches, half a step up or down."""
    left, top, right, foot = box
    wide, tall = max(24, right - left), max(24, foot - top)
    marks = noise((wide, tall), lattice, seed)[:foot - top, :right - left]
    stones.add(slice(top, foot), slice(left, right), np.where(np.abs(marks) > 0.42, np.sign(marks) * deep, 0))


def drums(stones, middle, top, foot, joints, half, slips=(), inks=()):
    """Round drums one on another: under each joint a lit lip, over it a line of shade. `slips` is how far
    each has been pushed to the side, `inks` what stone it is of."""
    edges = (top, *joints, foot)
    for number, (first, last) in enumerate(zip(edges, edges[1:])):
        slip = slips[number] if number < len(slips) else 0
        ink = inks[number] if number < len(inks) else 'stone'
        for row in range(first, last):
            bias = 0.7 if row == first and number else -1.6 if row == last - 1 and number + 2 < len(edges) else 0
            stones.put(row, middle + slip - half, rounded(half, bias), ink)


def ring(stones, middle, row, half, tall=4):
    """A torus round the shaft: bright over, dark under, a pixel or two out at each side."""
    for down in range(tall):
        stones.put(row + down, middle - half - (0 < down < tall - 1), rounded(half + (0 < down < tall - 1), (0.9, 0.5, -0.5, -1.9)[min(down, 3)]))


def ringed(stones, middle, top, foot, half=8):
    drums(stones, middle, top, foot, (top + 9, top + 31), half)
    worn(stones, (middle - half, top, middle + half + 1, foot), 5)
    ring(stones, middle, top + 13, half)
    ring(stones, middle, top + 18, half - 1, 3)


def squared(stones, middle, top, foot, half=9):
    """A pier of squared blocks, two to a course and then one; its near corner knocked off half way."""
    row, number = top, 0
    for tall in (8, 11, 9, 12, 10, 12, 12):
        last = min(foot, row + tall)
        cut = (None, -2, None, 3, None, 1, None)[number]
        for line in range(row, last):
            face = np.full(half * 2 + 1, 4.0 - number % 2 * 0.5)
            face[:2], face[-5:], face[-1] = 5.4, 2.4, 1.8
            if cut is not None:
                face[half + cut:], face[half + cut + 1] = np.minimum(face[half + cut:], 3.4), 4.2
                face[half + cut] = 1.6

            face += 1.1 if line == row else -2.2 if line == last - 1 else 0
            stones.put(line, middle - half, face, 'odd' if number == 3 else 'stone')

        row, number = last, number + 1
        if row >= foot:
            break

    worn(stones, (middle - half, top, middle + half + 1, foot), 17, 0.5, (7, 4))
    # the corner that is gone, and the raw stone inside
    for down, deep in enumerate((1, 3, 4, 5, 5, 4, 4, 2, 1)):
        stones.tones[top + 14 + down, middle - half:middle - half + deep] = np.nan
        stones.put(top + 14 + down, middle - half + deep, (2.6, 2.2) if down < 6 else (5.4, 4.4))


def eight_sided(stones, middle, top, foot, half=8):
    """Three of its sides are seen: one in the sun, one along it, one in the shade."""
    for row in range(top, foot):
        side = np.full(half * 2 + 1, 3.6)
        side[:5], side[-6:] = 5.4, 2.2
        side[5], side[-6], side[-1] = 4.6, 1.7, 2.6
        joint = (row - top) % 19
        stones.put(row, middle - half, side + (0.8 if joint == 0 and row > top else -1.7 if joint == 18 else 0))

    worn(stones, (middle - half, top, middle + half + 1, foot), 29, 0.6, (5, 8))
    ring(stones, middle, top + 1, half, 3)


def slipped(stones, middle, top, foot, half=8):
    """The frost of a thousand years has walked its drums apart, and one of them was never its own."""
    drums(stones, middle, top, foot, (top + 8, top + 15, top + 27), half, (0, 2, -1, 1), ('stone', 'odd', 'stone', 'stone'))
    worn(stones, (middle - half - 1, top, middle + half + 3, foot), 41)
    # what stands out over the drum under it throws a shade on that
    stones.add(slice(top + 15, top + 17), slice(middle - half, middle + half + 2), -0.9)


def split(stones, middle, top, foot, half=9):
    """A root has come down inside it: it stands in two halves, the root in the gap."""
    drums(stones, middle, top, foot, (top + 12, top + 29), half)
    worn(stones, (middle - half, top, middle + half + 1, foot), 53)
    for row in range(top, foot):
        x = middle + 1 + round(2.2 * np.sin((row - top) * 0.13 + 0.6))
        broad = 2 + (row - top) // 14
        stones.put(row, x - 1, (1.2,))
        stones.put(row, x, np.linspace(4.4, 2.2, broad), 'bark')
        stones.put(row, x + broad, (1.2, 4.6))


def turned(stones, middle, top, foot, half=8):
    """A small round one like a window's bar grown great: ring over ring down to a plain drum."""
    waist = half - 2
    for row in range(top, foot):
        stones.put(row, middle - waist, rounded(waist, 0.7 if row == top + 26 else 0))

    worn(stones, (middle - waist, top, middle + waist + 1, foot), 67)
    for row, own, tall in ((top + 2, half - 1, 3), (top + 7, half, 4), (top + 13, half - 1, 3), (top + 26, half, 4)):
        ring(stones, middle, row, own, tall)
