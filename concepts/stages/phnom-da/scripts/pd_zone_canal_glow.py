"""A lamp's light baked into what stands round it on the old canal's decks, in flat steps: warm and bright
near the flame, its own colour at the pool's edge, a step cooler on the side away from it; and the lamp's
streak on the water, broken into strokes that shift from beat to beat."""
import numpy as np

from pd_back_water_kit import picture_of
from pd_fx_lamps import round_light
from pd_fx_tools import glow
from pd_zone_canal_things import drawn

WARM = np.array((255, 190, 104), float)
COOL = np.array((0.8, 0.87, 0.95))
STEPS = 5


def warmth(shape, lamp, reach):
    """How much of the light falls on each pixel, 1 at the flame to 0 at `reach`, in flat steps."""
    rows, columns = np.mgrid[0:shape[0], 0:shape[1]]
    away = np.hypot(columns - lamp[0], (rows - lamp[1]) * 0.86) / reach

    return np.ceil(np.clip(1 - away, 0, 1) * STEPS) / STEPS


def in_lamplight(pixels, lamp, reach=40, strength=0.5, foot=None):
    """`pixels` lit by a lamp at (column, row) as far down as row `foot`; what is already light takes the
    most of it, as a lit face does."""
    share = warmth(pixels.shape, lamp, reach)
    if foot is not None:
        share[foot:] = 0

    rgb = pixels[..., :3].astype(float)
    face = 0.55 + 0.45 * np.clip(rgb.mean(-1) / 150, 0, 1)
    laid = (share ** 1.25 * strength * face)[..., None]
    lit = rgb * (1 + laid * 0.35) + (WARM - rgb) * laid
    solid = pixels[..., 3] > 0
    pixels[solid, :3] = np.clip(lit, 0, 255)[solid].astype(np.uint8)


WEST = np.array((238, 226, 180), float)


def west_lit(pixels, strength, box=None):
    """The straw break in the cloud lies low in the west: a thin pale rim on what faces it, on the left edge of
    everything solid in `box` (left, top, right, foot)."""
    left, top, right, foot = box or (0, 0, pixels.shape[1], pixels.shape[0])
    part = pixels[top:foot, left:right]
    solid = part[..., 3] > 200
    beside = pixels[top:foot, left - 1:left, 3] <= 200 if left else np.ones((foot - top, 1), bool)
    open_left = np.hstack([beside, ~solid[:, :-1]])
    thick = np.pad(solid, ((0, 0), (0, 1)))[:, 1:]
    rim = solid & open_left & thick
    part[rim, :3] = (part[rim, :3] * (1 - strength) + WEST * strength).astype(np.uint8)


def far_side(pixels, box):
    """The faces turned from the lamp in `box` (left, top, right, foot) go a step cooler."""
    left, top, right, foot = box
    part = pixels[top:foot, left:right]
    cool = part[..., :3].astype(float) * COOL
    part[..., :3] = np.where(part[..., 3:] > 0, cool, part[..., :3]).astype(np.uint8)


STREAK = [(255, 232, 170), (255, 198, 112), (226, 150, 74)]
# half its width on each row under the flame, 0 where the water is dark: thick and close at its head,
# ragged and far between toward the eye
HALVES = [5, 8, 7, 0, 6, 8, 0, 0, 7, 4, 0, 5, 0, 0, 3, 2]
SLIPS = [(0, 1, 0, -1), (0, -1, 1, 0), (1, 0, -1, 0), (-1, 0, 1, 1)]
# the light lies thinner on the water to both sides: (column from the middle, row, length)
GLEAMS = [(-34, 3, 9), (-24, 1, 7), (-20, 6, 11), (-28, 9, 6), (-15, 12, 5), (13, 2, 9), (17, 5, 6),
          (24, 0, 8), (20, 8, 13), (31, 4, 7), (12, 11, 6), (29, 11, 5)]
WIDE = 88


def streak(frame):
    """Sixteen across at its widest; each stroke has one end broken off and slips on its own beat."""
    pixels = drawn(WIDE, len(HALVES))
    middle = WIDE // 2
    for index, (column, row, length) in enumerate(GLEAMS):
        shown = length - (frame + index) % 4
        left = middle + column + (index + frame) % 2
        pixels[row, left:left + shown] = (*STREAK[1 if abs(column) < 22 else 2], 130 - abs(column))

    for row, half in enumerate(HALVES):
        if not half:
            continue

        slip = SLIPS[row % 4][frame]
        wide = max(2, half - (row + frame) % 3)
        for column in range(middle - wide + slip, middle + half + slip):
            off = abs(column - middle - slip)
            tone = 0 if off < half * 0.4 and row < 9 else 1 if off < half * 0.75 else 2
            pixels[row, column] = (*STREAK[tone], round(235 * (1 - row / (len(HALVES) + 5))))

        gap = middle + slip + (half - 2 if (row + frame) % 3 else -half + 2)
        pixels[row, gap] = 0

    return picture_of(pixels)


# the ferry's lamp once the storm has put the sky out: [first row, how many, half as wide] of each band its light lies in
BANDS = [(0, 4, 11), (6, 4, 9), (12, 3, 6)]


def column(frame):
    """Three bands of her lamp's light under each other on the dark water, ragged at both ends, smaller toward the eye."""
    pixels = drawn(44, 16)
    for band, (top, deep, half) in enumerate(BANDS):
        for row in range(deep):
            slip = SLIPS[(row + band) % 4][frame]
            wide = half - abs(row - deep // 2) * 2 - (row + frame + band) % 3
            for x in range(-wide, wide + 1):
                off = abs(x) / max(half, 1)
                tone = 0 if off < 0.34 and band < 2 else 1 if off < 0.7 else 2
                pixels[top + row, 22 + x + slip] = (*STREAK[tone], round((236 - band * 46) * (1 - off * 0.4)))
            loose = 22 + slip + (wide + 3 if (row + frame) % 2 else -wide - 6)
            pixels[top + row, loose:loose + 3] = (*STREAK[2], 120 - band * 24)

    return picture_of(pixels)


EMBER = (226, 122, 48)


def storm_halo():
    """The reach her lamp has in the dark: a long soft skirt round the lamp's own halo, no rim to it."""
    return glow(round_light(92, 1.35, 0.5) * 0.62, EMBER, levels=16)
