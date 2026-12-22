"""The old lamp niche in the knoll: the raiders' fire of last night burnt down to its coals, two candle ends still
alight beside them, and its soot up the lintel. And coals for whatever else burns charcoal in the cut."""
import numpy as np

from pd_art import painting
from pd_dress_hill_fire import warmed
from pd_dress_hill_tone import RAMPS
from pd_dress_hill_wall import ramped
from pd_fx_tools import wavy
from pd_hill_kit import picture_of, rgba
from pd_zone_cut_flames import FRAMES, fire, laid

# the painted niche without its left end, so the knoll keeps a whole jamb there, and the soot over it
PAINTED, SOOT = (63, 150, 95, 196), 12
WIDE, FLOOR, LINTEL = 32, 40 + SOOT, 3 + SOOT
HEAP = (17, 7.5, 3)
COALS = [(24, 16, 18), (44, 30, 30), (68, 48, 44)]
EMBERS = [(150, 36, 18), (224, 84, 26), (255, 176, 72)]
WAX = [(150, 104, 70), (206, 168, 118), (236, 214, 166)]
# each candle's left side and how tall it still stands, and its flame
STUBS = ((6, 6), (24, 4))
WICKS = [(7, FLOOR - 7, 1.7, 7.5, 0), (25, FLOOR - 5, 1.6, 7, 3)]
# how far the light reaches in each frame, a beat behind the flames
REACHES = (14, 13, 14, 15, 15, 14)


def opening():
    """The painted niche on the hearth's own canvas, a new left jamb cut where it was parted."""
    whole = painting('shaft-quarry', None, 48, keyed=False)
    stone = rgba(ramped(whole.crop(PAINTED), RAMPS['cut'][:7], low=2, high=150))
    tall = stone.shape[0]
    rng = np.random.default_rng(5)
    lie = np.repeat(rng.integers(0, 3, tall // 5 + 1), 5)[:tall]
    for row in range(tall):
        stone[row, :lie[row]] = 0
        stone[row, lie[row]:lie[row] + 2, :3] = (62, 21, 17)
        stone[row, 31 - (row // 7) % 3:] = 0
    stone[:2, :4] = stone[-2:, :3] = 0
    pixels = np.zeros((tall + SOOT, WIDE, 4))
    pixels[SOOT:] = stone

    return pixels


def sooted(pixels):
    """Its smoke has blackened the lintel and the stones over it, blown to the right as it went up."""
    rows, columns = np.mgrid[0:SOOT + 16, 0:WIDE]
    up = 1 - rows / (SOOT + 16)
    away = np.abs(columns - 15 - up * 6) / (11 - up * 3)
    thick = np.clip(1.25 - away - up * 0.62 + wavy(rows.shape, 5, 4, 8) * 0.28, 0, 1)
    steps = np.array((0, 0.28, 0.5, 0.66))[np.digitize(thick, (0.16, 0.4, 0.66))]
    dark = np.array((16, 10, 12), float)
    for row, x in zip(*np.nonzero(steps)):
        if pixels[row, x, 3]:
            pixels[row, x, :3] += (dark - pixels[row, x, :3]) * steps[row, x] * (1 if row < LINTEL else 0.3)
        elif row < SOOT:
            pixels[row, x] = (*dark, steps[row, x] * 255)

    return pixels


def stubs(pixels):
    """Two candle ends somebody stood on the sill beside the coals, their wax run down."""
    for x, tall in STUBS:
        for up in range(tall):
            pixels[FLOOR - 1 - up, x:x + 3] = [(*tone, 255) for tone in (WAX[2], WAX[1], WAX[0])]
        pixels[FLOOR - 1, x - 1:x + 4] = [(*WAX[tone], 255) for tone in (1, 2, 1, 1, 0)]

    return pixels


def heaped(pixels, frame, heap=HEAP, floor=FLOOR):
    """The charcoal, its cracks glowing by turns."""
    middle, half, tall = heap
    wide = pixels.shape[1]
    rng = np.random.default_rng(12)
    lumps = rng.integers(0, 3, (8, wide // 2 + 1))
    glow = wavy((8, wide), 4, 3, 30) + 0.5 * np.sin(np.arange(wide)[None] * 0.9 + frame / FRAMES * 2 * np.pi)
    for x in range(int(middle - half), int(middle + half) + 1):
        high = round(tall * (1 - ((x - middle) / half) ** 2) + rng.uniform(-0.7, 0.7))
        for up in range(max(high, 1)):
            near = 1 - abs(x - middle) / half
            heat = glow[up, x] * 0.7 + near * 0.55 - up * 0.04
            tone = EMBERS[min(int((heat - 0.5) / 0.34), 2)] if heat > 0.5 else COALS[lumps[up, x // 2]]
            pixels[floor - up, x] = (*tone, 255)

    return pixels


def hearth(frame):
    """`cut-hearth`: its last row is the sill's, its soot the first dozen."""
    pixels = heaped(stubs(opening()), frame)
    lit = warmed(picture_of(pixels), 14, FLOOR - 6, REACHES[frame], 0.46)
    pixels = sooted(rgba(lit))

    return picture_of(laid(pixels, fire((WIDE, pixels.shape[0]), WICKS, frame)))


def hearths():
    return {f'cut-hearth-{frame}': hearth(frame) for frame in range(FRAMES)}
