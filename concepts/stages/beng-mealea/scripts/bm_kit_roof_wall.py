"""The Gallery Roofs' own stone, painted once for the whole of their road: carved roof stones between the
piers that carry them, a ridge of deep capping stones, the row of buds along the eave, and the calm blue
wall of the gallery under it."""
import numpy as np

import bm_kit_roof_plan as plan
from bm_kit_matter import calmed, noise
from bm_kit_pass_bond import OPEN, bond
from bm_kit_pass_faces import tones_of
from bm_kit_pass_slabs import laid_slabs
from bm_kit_pass_wear import corners_off, cracks, patch_of
from bm_kit_road_stones import Stones, coping, quoins
from bm_kit_roof_blocks import repainted
from bm_kit_roof_eave import CORNICE, PETALS, moulding, petals
from bm_kit_roof_growth import burst, lichen
from bm_kit_roof_holes import holed
from bm_kit_roof_light import COOL, SUNNY, WARM, bands, surface
from bm_kit_roof_stones import slope, weathered
from bm_kit_roof_window import window

# a walk line as low as this is the floor of an open bay
BAY = 184
# and under this row every eave is over
EAVES = 168
COURSES = (17, 22, 15, 20, 28, 14, 19, 24, 16, 21, 18, 25, 17)
LAID = dict(wides=(18, 46), split=0.14, deep=0.16, slipped=0.08)
FACE = dict(base=2.6, own=0.3, damp=0.4, patch=0.45, light=1.2, low=0.7, joint=0.5, tight=0.6, kinds=(0.6, 0.12, 0.06, 0.1, 0.04, 0.08))
QUOIN = dict(FACE, base=3.3, own=0.35, damp=0.2, light=1.9, tight=0.35, kinds=(0.62, 0.16, 0.1, 0.12, 0, 0))
RIDGE = dict(
    face=((0, 0.3, 0.32, 0.6, 0.62, 0.86, 1), (5.9, 5.6, 4.9, 4.7, 4.1, 3.8, 2.6)), own=0.4, rough=1.0, cracked=0.3, wide=(18, 47), tall=(8, 11), gap=2,
)


def pier(stones, spot, foot, random):
    """A pier under the ridge: one stone wide and two by turns, from the ground up to `top`."""
    left, right, top = spot
    row, turn = foot, int(random.integers(0, 2))
    while row - top > 6:
        tall = min(int(random.integers(11, 19)), row - top)
        tall = row - top if row - top - tall < 7 else tall
        cut = left + (right - left) * (2 + turn % 2) // 5 + int(random.integers(-2, 3)) if turn % 3 else right
        stones.open((left, row - tall, right - left, tall))
        for first, last in ((left, cut), (cut, right)):
            if last > first:
                stones.lay('quoin', (first, row - tall, last - first - 1, tall - 1))

        row, turn = row - tall, turn + 1


def laid_stones(road, top, seed):
    random = np.random.default_rng(seed)
    size = road.width, len(road.solid) * 8
    stones = Stones(corners_off(bond(size, COURSES, LAID, seed), 0.16, seed + 1))
    for left, right in plan.PIERS:
        highest = int(top[left:right].min()) + 9
        pier(stones, (left, right, highest), 216, random)

    for side in road.sides():
        if side.foot - side.top > 16:
            quoins(stones, road, side, side.top if side.under_roof else side.top + 9, random)

    return stones


def roofed(tones, band, top, seed):
    """The carved slopes over the wall, each from under the ridge down to its own eave."""
    random = np.random.default_rng(seed)
    under = np.full(tones.shape, OPEN)
    for left, right, foot, has_petals in plan.ROOFS:
        ends = foot - CORNICE - (PETALS if has_petals else 0)
        slope(tones, under, (left, right, ends, int(top[left:right].min())), random)
        band[ends:, left:right] = COOL
        band[ends:foot - 3, left:right] = WARM
        if has_petals:
            tones[ends:ends + PETALS, left:right], shade = petals(right - left, random)
            band[ends:ends + PETALS, left:right] = np.where(shade, COOL, WARM)

        tones[ends:foot, right - 1] = 0.6
        run_out(tones, band, (left, right, foot), int(random.integers(1 << 20)))

    return under


def run_out(tones, band, stretch, seed):
    """The cornice of a stretch, its ends going a little way over the piers beside it, and its shade."""
    left, right, foot = stretch
    first, last = max(0, left - 2), min(tones.shape[1], right + 3)
    rows = slice(foot - CORNICE, foot)
    tones[rows, first:last] = moulding(last - first, seed)
    tones[rows, last - 1] = 0.8
    band[rows, first:last] = np.where(np.arange(CORNICE) < 2, WARM, COOL)[:, None]
    under = tones[foot:foot + 2, first:last]
    under[:] = np.maximum(under - 1.6, 0.5)


def wall(road, seed):
    """Tones, and the ramp each is on, in the road's own columns."""
    top = surface(road)
    stones = laid_stones(road, top, seed)
    labels = stones.labels
    others = {name: QUOIN for name, _ in stones.of('quoin')}
    tones = cracks(calmed(tones_of(labels, FACE, seed + 10, others=others)), labels, plan.CRACKS, seed + 11)
    tones = repainted(tones, stones, others, seed + 19)

    band = bands(labels, top, seed + 12)
    warmer = patch_of(labels, plan.WARMER)
    under = roofed(tones, band, top, seed + 13)
    band[warmer & (under == OPEN) & (band == COOL) & (np.arange(len(band))[:, None] > EAVES)] = WARM

    carved = under != OPEN
    band = np.where(carved | eaves(tones.shape), band, graded(tones, band, labels, seed + 20))
    band[carved] = bands(under, top, seed + 14)[carved]
    tones = np.where(carved, weathered(tones, seed + 15) - 0.9 * (band == COOL), tones)

    tones, band = lichen(tones, band, plan.LICHENS, seed + 16)
    tones, band = holed(tones, band, plan.BROKEN, seed + 17)
    for x, y, wide, tall, gone in plan.WINDOWS:
        tones[y:y + tall, x:x + wide], band[y:y + tall, x:x + wide] = window(wide, tall, gone) - 0.2, COOL

    return ridged(road, stones, (tones, band), seed + 18)


def eaves(shape):
    """The petals and cornices, which have light of their own."""
    out = np.zeros(shape, bool)
    for left, right, foot, has_petals in plan.ROOFS:
        out[foot - CORNICE - (PETALS if has_petals else 0):foot, max(0, left - 2):right + 3] = True

    return out


def graded(tones, band, labels, seed):
    """No block is brown to its foot, and no joint is: a course under the sun it is blue again."""
    size = tones.shape[::-1]
    foot = np.zeros(tones.shape)
    for down in range(1, 8):
        foot = np.where((np.roll(labels, -down, 0) != labels) & (foot == 0), down, foot)

    blue = (foot > 0) & (foot < 5.5 + noise(size, (6, 3), seed) * 3) | (tones < 1.4)

    return np.where((band == WARM) & blue, COOL, band)


def ridged(road, stones, painted, seed):
    """The capping stones of every walk line: the sun on their upper half, or, on the floor of an open bay,
    only what is left of it."""
    tones, band = painted
    random = np.random.default_rng(seed)
    for edge in road.tops():
        coping(stones, edge, road.first, RIDGE, random)

    tones = laid_slabs(tones, stones.labels, stones, RIDGE, seed + 1)
    ragged = noise(tones.shape[::-1], (6, 3), seed + 2) * 2.2
    for name, (_, row, _, tall) in stones.of('cap'):
        down = np.arange(len(band))[:, None] - row + ragged
        in_bay = WARM if row >= BAY else SUNNY
        mine = stones.labels == name
        band[mine] = np.where(down < tall * 0.56, in_bay, in_bay + 1)[mine]

    return burst(tones, band, road, plan.BURST, seed + 3)
