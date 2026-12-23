"""The clouds over the moat, on a strip that drifts by itself: each drawn as the heap of round heads it is,
lit from the low sun on its left, its foot gone out into the haze in level streaks. No two are alike."""
import numpy as np

from bm_art import without_specks
from bm_kit_matter import LIGHT, calmed, noise
from bm_scene_crossing_parts import clear, lay, picture

# the strip goes on round its own sides; the clouds' feet are about this row
STRIP, FOOT = 712, 128
# shade as cool and pale as the sky round it, then cream
CLOUD = np.array(((150, 196, 190), (174, 212, 199), (200, 223, 195), (228, 233, 203), (246, 236, 203), (255, 249, 226)), float)
# what each is heaped of: (its middle, its foot's row, seed), then its heads as (across, up, how big)
TOWERING = ((-46, 5, 11), (-30, 10, 14), (-10, 12, 16), (14, 11, 16), (36, 8, 13), (52, 4, 9), (-36, 25, 11), (-20, 30, 14), (4, 31, 16), (26, 26, 13),
            (-12, 47, 13), (8, 50, 14), (24, 42, 10), (-4, 62, 11), (11, 64, 10))
LONG = ((-62, 4, 8), (-48, 8, 10), (-30, 9, 12), (-10, 8, 11), (10, 10, 13), (32, 8, 11), (50, 6, 9), (66, 3, 6), (-38, 20, 8), (4, 23, 10), (20, 21, 9))
STEPPED = ((-40, 5, 9), (-24, 9, 12), (-4, 10, 13), (18, 9, 12), (36, 5, 9), (-14, 26, 11), (4, 28, 11), (24, 22, 9), (-8, 40, 9), (6, 38, 8))
LOW = ((-36, 3, 7), (-22, 5, 9), (-4, 6, 10), (14, 5, 9), (30, 3, 7), (-8, 15, 7))
BROKEN = ((-52, 3, 6), (-40, 7, 9), (-26, 5, 8), (2, 4, 7), (16, 8, 11), (32, 6, 9), (46, 3, 6), (12, 21, 7))
BANKS = ((LOW, 34, 0, 3), (TOWERING, 126, 2, 7), (LONG, 252, 4, 11), (STEPPED, 372, 8, 19), (BROKEN, 474, 2, 23), (LOW, 556, 6, 31), (LONG, 640, 2, 43))


def budded(heads, seed):
    """Every head with the smaller ones that swell out of its upper side, each with what it is part of."""
    random = np.random.default_rng(seed)
    out = []
    for across, up, size in sorted(heads, key=lambda head: -head[1]):
        out.append((across, up, size, across, up, size))
        for turn in np.linspace(-0.15, 1.15, 6) * np.pi + random.uniform(-0.2, 0.2, 6):
            small = size * random.uniform(0.3, 0.5)
            away = size * random.uniform(0.72, 0.92)
            out.append((across + away * np.cos(turn), up + away * 0.86 * np.sin(turn), small, across, up, size))

    return out


def cloud(heads, seed):
    """Tones of one, NaN in the air: the upper heads first, each lower one before them. The whole of it
    turns from cream on its sunny side to mint on the other; a head only shades that a little."""
    wide = round(max(abs(x) + size for x, _, size in heads)) * 2 + 28
    tall = round(max(up + size for _, up, size in heads)) + 22
    y, x = np.mgrid[0:tall, 0:wide].astype(float)
    ragged = noise((wide, tall), (5, 4), seed) * 0.12 + noise((wide, tall), (2, 2), seed + 1) * 0.08
    billow = noise((wide, tall), (8, 5), seed + 2) * 0.4
    tones = np.full((tall, wide), np.nan)
    spread = max(abs(across) for across, _, _ in heads) + 1
    at = lambda across, up, size: ((x - wide / 2 - across) / size, (y - (tall - 6 - up)) / (size * 0.86))
    for across, up, size, own_x, own_up, own_size in budded(heads, seed):
        over, down = at(across, up, size)
        whole = np.sum(np.array(at(own_x, own_up, own_size)) * LIGHT[:, None, None], 0)
        lit = over * LIGHT[0] + down * LIGHT[1]
        side = -own_x / spread * 1.3 + min(1, up / tall) * 0.8
        tone = 3.1 + side + whole * 1.5 + lit * 0.6 + billow
        shown = (np.hypot(over, down) + ragged < 1) & (np.isnan(tones) | (lit > -0.25 + ragged * 2))
        # no shade of it is ever bluer than the air beside it, or that would read as a hole in the cloud
        tones = np.where(shown, np.clip(tone, 1.7, 5), tones)

    torn = noise((wide, tall), (26, 1.8), seed + 4) * 0.5 + 0.5
    tones[torn > (tall - y - 0.5) / 15] = np.nan

    return calmed(tones, 2)


def drawn(heads, seed):
    tones = cloud(heads, seed)
    steps = np.clip(np.nan_to_num(tones).round().astype(int), 0, len(CLOUD) - 1)

    return without_specks(picture(CLOUD[steps], ~np.isnan(tones)), 12)


def clouds():
    out = clear(STRIP * 2)
    for heads, middle, low, seed in BANKS:
        piece = drawn(heads, seed)
        for x in (middle, middle + STRIP):
            lay(out, piece, x - piece.width // 2, FOOT + low)

    # what runs over its end comes in again at its beginning
    whole = clear(STRIP)
    whole.alpha_composite(out.crop((STRIP, 0, STRIP * 2, out.height)))
    whole.alpha_composite(out.crop((0, 0, STRIP, out.height)))
    pixels = np.asarray(whole).copy()
    pixels[FOOT + 1:] = 0

    return picture(pixels[..., :3].astype(float), pixels[..., 3] > 0)
