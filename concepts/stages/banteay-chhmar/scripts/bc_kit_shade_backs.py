"""The painted walls at the back of the hollows of Banteay Chhmar's shaded zones, 208 rows tall, their last
row on the hollow's floor, laid from the hollow's left end on. The maps' hollows are 32 to 56 deep and 80 to
144 wide, so each wall tells its whole story in its lowest rows and first columns, and goes on above and
beside for a deeper or longer one. All stand in mid tones: a dark raider reads before every part of them."""
import numpy as np

from bc_kit_shade_air import few, into_air, round_lamp, shaft, tinted, warmed
from bc_kit_shade_gallery import BUFF, COOL, MOSS, WARM
from bc_kit_shade_growth import crusts, fern, ledge_moss
from bc_kit_shade_lay import ashlar
from bc_kit_shade_matter import calmed, noise, paint, sheet_of, stacked
from bc_kit_shade_stones import Stone, each, pile, shaded

SIZE = WIDE, TALL = 384, 208
STONE = np.array([BUFF, WARM, COOL])
INSIDE = dict(base=4.0, joint=0.6, rough=0.7, round=0.4, edge=1.8, turn=1.8, own=0.32, shy=0.5, mix=(0.6, 0.15, 0.25),
              chips=0.2, tilt=0.3, lean=0.8, corner=(1.0, 2.4), wides=(3, 4, 5, 6, 7, 8), small=0.2)
AIR, SUN = (112, 134, 126), (246, 238, 198)
# what lies at the wall's foot: middle, wide, tall, tilt, how far up
HEAPS = ((80, 27, 13, -4, 0), (99, 18, 10, 7, 0), (87, 16, 9, 12, 11), (9, 19, 8, -3, 0), (212, 24, 11, 3, 0),
         (232, 13, 8, -8, 0), (330, 30, 14, -6, 0), (349, 15, 9, 10, 0), (336, 14, 8, 15, 13))


def band(tones, row, profile, seed):
    """A moulding along the whole wall, `profile` its tones from its lit edge down, worn here and there."""
    wear = noise((WIDE, 16), (9, 3), seed)
    for step, tone in enumerate(profile):
        tones[row + step] = tone + np.where(wear[step] > 0.5, 0.8, 0) - np.where(wear[step] < -0.55, 1.0, 0)


def window(tones, left, foot):
    """One of the gallery's stone windows: a frame and turned balusters before a paler outside."""
    wide, tall = 41, 28
    tones[foot - tall:foot, left:left + wide] = 6.6
    tones[foot - tall:foot - tall + 3, left:left + wide] = np.array([2.2, 1.6, 1.0])[:, None]
    tones[foot - 2:foot, left:left + wide] = np.array([6.8, 4.0])[:, None]
    tones[foot - tall:foot, left:left + 3], tones[foot - tall:foot, left + wide - 2:left + wide] = 1.6, 5.2
    for i in range(5):
        x = left + 5 + i * 7
        for row in range(foot - tall + 3, foot - 2):
            at = row - (foot - tall + 3)
            slim = at in (4, 5, 11, 12, 18, 19)
            tones[row, x + slim:x + 5 - slim] = np.array([4.8, 4.2, 3.2, 2.2, 1.2])[slim:5 - slim] - (0.8 if at in (3, 10, 17) else 0)


def fallen(heaps, seed):
    """Blocks of the vault that lie where they fell, against the wall's foot."""
    random, stones = np.random.default_rng(seed), []
    for x, wide, tall, tilt, up in heaps:
        stones.append(Stone(x, TALL - up - tall / 2, wide, tall, tilt, random.uniform(1.5, 3), (int(random.integers(0, 4)), 3.0), int(random.integers(0, 3)), random.normal(-0.3, 0.3)))
    laid = pile(SIZE, stones, seed + 1, warp=0.7)
    tones = shaded(laid, dict(INSIDE, base=4.0, edge=2.6, turn=2.4))

    return paint(np.where(laid['deep'] == -0.5, 0.4, np.where(laid['deep'] > 0, tones, np.nan)), STONE, each(laid, 'kind'))


def corbelled(tones, ledges):
    """The vault leans in: each of its steps has a worn lit lip and throws its shade on the step below, and
    each lies a little deeper in the dark than the one under it."""
    rows = np.arange(TALL)
    for i, row in enumerate(ledges):
        band(tones, row, (5.6, 4.6, 3.8, 0.8, 1.6, 2.4), 40 + i)
        tones[row + 6:row + 9] -= np.array([1.2, 0.8, 0.4])[:, None]
    tones -= np.select([rows < ledges[0], rows < ledges[2], rows < ledges[3]], [1.6, 1.0, 0.5], 0)[:, None]


def gallery():
    """The inside of the fallen vault: a plinth, old blocks with a baluster window or two, a cornice, then
    the corbelled courses that lean in. One shaft of light comes in by a hole and ends on the floor."""
    foot = TALL - 11
    laid = pile(SIZE, ashlar(SIZE, 5, INSIDE), 7, warp=0.6)
    tones = calmed(shaded(laid, INSIDE))
    corbelled(tones, (34, 66, 94, 118, 140))
    band(tones, foot, (6.2, 5.2, 4.6, 1.2, 5.0, 3.8, 1.4, 4.4, 3.8, 3.2, 2.0), 10)
    for left in (112, 262):
        window(tones, left, foot - 7)

    grown = paint(ledge_moss(laid, 15, 0.22, (1.0, 2.6)), MOSS), paint(np.where(laid['deep'] > 1, crusts(SIZE, 16, 34, (1.0, 2.2)), np.nan), COOL[3:7])
    art = into_air(stacked(paint(tones, STONE, each(laid, 'kind')), *grown), AIR, 0.3)
    art = tinted(art, shaft(SIZE, (4, 60), (50, TALL - 1), (15, 27), 21), SUN, 0.62)
    pool = round_lamp(SIZE, (52, TALL - 2), 40, 23) * (np.arange(TALL)[:, None] > TALL - 26)
    art = warmed(stacked(art, into_air(fallen(HEAPS, 31), (96, 120, 114), 0.2)), pool, (0.42, 0.36, 0.16))

    ferns = sheet_of(*SIZE)
    for x, up, size in ((70, 4, 12), (22, 3, 10), (104, 5, 9), (206, 6, 11), (320, 5, 12)):
        fern(ferns, (x, TALL - up), size, np.random.default_rng(x), up=True)

    return few(stacked(art, into_air(paint(ferns, MOSS), AIR, 0.12)), 32)
