"""The wall's tones in their colours: grey-buff stone, streaks where rain runs down, pale and rust-orange
lichen, moss at the foot, and the hard shade of the roof that is left.
"""
import numpy as np

from bc_layers_temple_kit import field, image, noise
from bc_layers_temple_masonry import CLEAR

# joint, shade, face, lit, edge toward the sun
STONE = [(56, 74, 80), (84, 98, 98), (112, 120, 109), (143, 143, 120), (178, 172, 138)]
WET = [(52, 71, 78), (76, 93, 95), (100, 111, 106), (127, 133, 117), (160, 158, 131)]
PALE = [(58, 77, 80), (90, 106, 100), (120, 130, 113), (150, 153, 126), (184, 182, 148)]
RUST = [(70, 78, 76), (108, 95, 80), (140, 112, 84), (166, 132, 92), (190, 158, 114)]
MOSS = [(46, 68, 62), (68, 88, 68), (90, 106, 74), (114, 127, 86), (142, 150, 102)]
# the many-armed panel alone: warmer and cleaner, so the eye goes there first
CALM = [(52, 69, 75), (90, 99, 93), (130, 131, 110), (170, 163, 130), (208, 198, 156)]
# the crest of the broken top, toward the sun
CREST = [(56, 74, 80), (96, 106, 100), (134, 137, 119), (182, 176, 144), (222, 210, 168)]
MATTERS = [STONE, WET, PALE, RUST, MOSS, CALM, CREST]
SHADE, IN_SHADE = np.array((44, 70, 82), float), 0.34


def spots(shape, share, step, seed):
    values = field(shape, step, seed) * 0.7 + field(shape, 3, seed + 1) * 0.3

    return values > np.quantile(values, 1 - share)


def rain(shape, line, seed):
    """Streaks from the top line down, each a few pixels wide, long and short."""
    height, width = shape
    strong = noise(width, 5, seed) * 0.6 + noise(width, 23, seed + 1) * 0.4
    reach = line + np.clip(strong - 0.52, 0, 1) * 420
    rows = np.arange(height)[:, None]

    return (rows < reach[None]) & (strong > 0.52)[None]


def matters(shape, line, carved, calm):
    """Which ramp each pixel takes. `carved` ground keeps most of its lichen off, `calm` all of it."""
    height, width = shape
    rows = np.arange(height)[:, None]
    kind = np.zeros(shape, int)
    kind[rain(shape, line, 21)] = 1
    kind[spots(shape, 0.13, (16, 9), 23)] = 2
    near_top = np.clip(1 - (rows - line[None]) / 26, 0, 1)
    crust = (spots(shape, 0.2, (9, 5), 25) & (near_top > 0.35)) | spots(shape, 0.016, (8, 5), 27)
    kind[crust & (~carved | spots(shape, 0.25, (6, 5), 28))] = 3
    kind[(rows > 156) & (kind != 3)] = 1
    foot = np.clip(1 - np.abs(rows - 150) / 13, 0, 1) * field(shape, (15, 7), 29)
    kind[(foot > 0.52) | (spots(shape, 0.24, (10, 4), 31) & (near_top > 0.7))] = 4

    crest = (rows - line[None] < 4) & (kind != 4)
    kind[crest & (kind != 3)] = 6
    kind[calm] = 5

    return kind


def under_roof(shape, spans):
    """The hard shade of the roof that is left: it falls down and to the right, its edge a stair."""
    height, width = shape
    rows, columns = np.mgrid[:height, :width]
    shade = np.zeros(shape, bool)
    for left, right, depth in spans:
        # the edge falls four columns for three rows, in steps of three
        lean = rows // 3 * 4
        foot = depth + np.round(noise(width, 12, left) * 5) * 2
        shade |= (columns > left + lean * 0.5) & (columns < right + 14) & (rows < foot[None])

    return shade


def coloured(tones, kind, shade=None):
    out = np.zeros((*tones.shape, 4), np.uint8)
    solid = tones != CLEAR
    ramps = np.array(MATTERS, np.uint8)
    out[solid, :3] = ramps[kind[solid], tones[solid]]
    out[solid, 3] = 255
    if shade is not None:
        dim = solid & shade
        out[dim, :3] = (out[dim, :3] * (1 - IN_SHADE) + SHADE * IN_SHADE).round()

    return image(out)
