"""A lamp of the old canal on its own: its light, its amber breath and its streak on the water; and the column a near
window's light lies in on the water before the flood's front, which hides the strip's own."""
import numpy as np
from PIL import Image

from pd_back_water_kit import pixels_of
from pd_back_water_land import HEIGHT

LINE = 164
AMBER = np.array((255, 178, 92))
GLOW = 13


def lamp_light(dark, shining, line=LINE):
    """Only a lamp's own warm light, its reflection with it, in a soft amber breath that carries
    through the rain; and the column the strip starts at."""
    before, after = (pixels_of(one).astype(int) for one in (dark, shining))
    changed = np.abs(before - after).max(-1) > 6
    warm = changed & (after[..., 0] > after[..., 2] + 34)

    rows, columns = np.nonzero(warm & (after[..., 0] > 225) & (np.arange(HEIGHT)[:, None] < line))
    ys, xs = np.mgrid[0:HEIGHT, 0:dark.width]
    away = np.hypot(xs - columns.mean(), (ys - rows.mean()) * 1.1)
    share = np.ceil(np.clip(1 - away / GLOW, 0, 1) * 5) / 5
    around = (share > 0) & ~warm
    out = np.where(warm[..., None], after, 0)
    out[around] = np.column_stack([np.tile(AMBER, (around.sum(), 1)), np.round(share[around] * 96)])

    streak(out, columns, line)
    shown = np.flatnonzero((out[..., 3] > 0).any(0))
    left, right = int(shown.min()), int(shown.max()) + 1

    return Image.fromarray(out[:, left:right].astype(np.uint8)), left


STREAK, CORE = (255, 178, 92), (255, 220, 150)
STREAK_GAPS = {3, 6, 8, 11, 13}
STREAK_SHIFTS = (0, -1, 0, 1, 1, -1, 0)


def streak(out, columns, line, rows=15):
    """The lamp broken on the rippled water under it: short warm strokes, wider and fainter the
    nearer they come, each off to one side of the one before it and some rows left dark."""
    middle = round(columns.mean())
    half = max(1, round((columns.max() - columns.min()) / 2))
    for row in range(1, rows + 1):
        if row in STREAK_GAPS:
            continue

        reach = max(1, min(half, 3) - 1 + round(row * 0.2))
        shift = STREAK_SHIFTS[row % len(STREAK_SHIFTS)]
        alpha = round(245 * (1 - row / (rows + 9)))
        out[line + row, middle - reach + shift:middle + reach + shift + 1] = (*STREAK, alpha)
        if row < 8:
            out[line + row, middle + shift - 1:middle + shift + 1] = (*CORE, alpha)


# a near window's light, taller than a far one's: the stroke of its column on each row from the house's waterline to
# the flood's front, (first column from the middle, how long), 0 long where a dark band of the water goes by
COLUMN = [(-2, 5), (-1, 3), (0, 0), (-2, 4), (-1, 3), (-3, 5), (0, 0), (-1, 3), (-2, 5), (0, 0), (0, 2), (-2, 4), (0, 0),
          (-1, 4), (0, 0), (-1, 2)]
COLUMN_TONES = [(255, 226, 158), (255, 190, 104), (232, 148, 72)]


def glint(frame):
    """One beat of a lit window's column on the water, swaying as the water does, a bright middle in its nearer strokes."""
    pixels = np.zeros((len(COLUMN), 14, 4), np.uint8)
    for row, (start, long) in enumerate(COLUMN):
        left = 7 + start + round(0.9 * np.sin(row * 0.8 + frame * np.pi / 2))
        shown = long - (long > 3 and (row + frame) % 3 == 0)
        pixels[row, left:left + shown] = (*COLUMN_TONES[1 if row < 10 else 2], 240 - row * 6)
        if long > 2 and row < 10:
            pixels[row, left + 1:left + 3] = (*COLUMN_TONES[0], 245 - row * 6)

    return Image.fromarray(pixels)
