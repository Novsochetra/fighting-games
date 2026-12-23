"""Open water with depth, in the moat's colours and the half steps between them: a pale mirror far off, two
quiet teals behind the fighters, deeper and darker the nearer it comes. Its bands run level and tear into
each other; the light that moves on it is on layers of its own (bm_scene_crossing_sparkle.py)."""
import numpy as np
from PIL import Image

from bm_glow import threshold
from bm_kit_matter import calmed, noise
from bm_scene_crossing_parts import SHORE, WATERS, parts_of, picture, strokes

FOOT = 216
# how light the water lies, in steps of its ramp, on the way from the far shore to the viewer's feet
DEPTH = ((SHORE, 5.1), (145, 4.6), (151, 4.2), (158, 3.7), (166, 3.2), (182, 2.8), (191, 2.3), (202, 1.9), (216, 1.4))
# the moat's ramp with the step half way between every two of its own
FINE = np.array([WATERS[i // 2] if i % 2 == 0 else (WATERS[i // 2] + WATERS[i // 2 + 1]) / 2 for i in range(15)]).round()
# the glow the low sun lays on the still water: its middle on the plate, how wide and how strong
GLOW = (96, 74, 1.15)


def depth(rows):
    at, tones = zip(*DEPTH)

    return np.interp(rows, at, tones)


def mirrored(image, shore, squash=1.0, wave=1.6, seed=3):
    """What stands over the row `shore`, upside down on the rows under it, each row slipped a little to
    the side as ripples do. Returns its colours and where it is solid."""
    rgb, solid = parts_of(image)
    height = FOOT - shore
    down = np.arange(height)
    source = np.clip(shore - 1 - (down * squash).astype(int), 0, image.height - 1)
    slip = (np.random.default_rng(seed).uniform(-1, 1, height) * wave * (0.6 + down / 14)).round().astype(int)
    columns = (np.arange(image.width)[None] + slip[:, None]).clip(0, image.width - 1)

    return rgb[source[:, None], columns], solid[source[:, None], columns] & (down * squash < shore)[:, None]


def broken(tones, width, seed, top=SHORE, strength=1.0, **spacing):
    """Level strokes of light and of shade over still tones."""
    out = tones.copy()
    for sign, own in ((1, seed), (-1, seed + 7)):
        for row, start, end in strokes(width, (top, top + len(tones)), own, **spacing):
            out[row - top, max(0, start):max(0, end)] += sign * strength

    return out


def painted(tones, solid=None, dither=0.16):
    """Steps of the ramp as colours, dithered only close to the edge between two."""
    height, width = tones.shape
    whole = np.floor(tones)
    share = np.clip((tones - whole - 0.5) / dither + 0.5, 0, 1)
    step = np.clip(whole + (threshold(height, width) < share), 0, len(WATERS) - 1).astype(int)

    return picture(WATERS[step], np.ones(tones.shape, bool) if solid is None else solid)


def in_halves(tones, solid=None):
    """Tones as colours in half steps, with clean level edges."""
    step = np.clip((tones * 2).round().astype(int), 0, len(FINE) - 1)

    return picture(FINE[step], np.ones(tones.shape, bool) if solid is None else solid)


def far_water(sky):
    """The whole of the still water as the plate shows it, from the far shore to the screen's foot: what of
    the sky's light lies on it only far off, then one band into the next with torn level edges."""
    size = (sky.width, FOOT - SHORE)
    rows, column = np.arange(SHORE, FOOT)[:, None], np.arange(sky.width)[None]
    middle, wide, strong = GLOW
    near = np.clip((rows - SHORE) / (FOOT - SHORE), 0, 1)
    glow = strong * np.exp(-((column - middle) / (wide * (0.75 + near))) ** 2) * np.clip(1.15 - near * 2.2, 0, 1)
    swell = noise(size, (150, 9), 8) * 0.16 + noise(size, (58, 3), 9) * 0.2 + noise(size, (24, 1.7), 10) * 0.13
    tones = depth(rows) + glow + swell * (0.6 + near)

    return in_halves(calmed(tones))


def onto_foot(water, height=FOOT):
    out = Image.new('RGBA', (water.width, height))
    out.paste(water, (0, height - water.height))

    return out

