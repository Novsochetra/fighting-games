"""The grove on the dyke's inland slope, a nearer plane than the paddies, that stands between the fields and the
lake at every step of the way up."""
import numpy as np
from PIL import Image

from np_art import graded
from np_fit import toward
from np_planes import calmed
from np_zone_edge_kit import blank, cut_below, few, lay, lit, mirrored, parts
from np_zone_edge_land import HAZE, bushes
from np_zone_edge_tone import settled

# the picture runs on, empty, as far as its plane goes by
GROVE_LONG = 1250
# a hero comes up the stair before the grove, so it stands back from him
GROVE_HAZE = 0.31
# its shade was painted a little mauve, and its fans are full of single specks: patches so small join what is round them
SAGE, SPECKS, ALIKE = dict(multiply=(0.93, 1.0, 0.88), saturation=1.0), 5, 0.12


# (which clump, column, foot) from the back of the slope to its front; the gaps on the left let
# the fields through, never the lake
UNDERGROWTH = [
    (4, 340, 140), (2, 352, 146), (0, 330, 152), (3, 346, 156), (1, 322, 164),
    (4, 344, 168), (2, 298, 172), (3, 334, 176), (0, 352, 180), (1, 310, 182),
    (2, 290, 190), (4, 288, 183), (4, 326, 190), (3, 350, 192),
]


def leaning(piece, lean):
    """A palm that leans: each row slid sideways by its height over the foot, whole pixels."""
    pixels = np.asarray(piece)
    reach = round(piece.height * abs(lean))
    out = np.zeros((piece.height, piece.width + reach, 4), np.uint8)
    for row in range(piece.height):
        slid = round((piece.height - row) * abs(lean))
        left = reach - slid if lean > 0 else slid
        out[row, left:left + piece.width] = pixels[row]

    return Image.fromarray(out)


def grove():
    """Seen dark against the open water: two sugar palms leaning out over the fields, one broad
    crown behind them and low shrubs, with holes that show the paddies."""
    canvas = blank(GROVE_LONG)
    palms = parts('edge-mid')[0]
    great = parts('cause-mid', gap=2)[2]
    wood = great.crop((34, 0, 96, great.height - 22))
    for piece, x, foot in [
        (toward(shaded(wood), HAZE, 0.14), 320, 168),
        (toward(shaded(cut_below(mirrored(palms), 14)), HAZE, 0.1), 302, 150),
        (shaded(leaning(cut_below(palms, 14), 0.22), 0.4), 282, 172),
    ]:
        lay(canvas, piece, x, foot)

    clumps = bushes()
    for i, (kind, x, foot) in enumerate(UNDERGROWTH):
        deep = 0.35 + 0.3 * i / len(UNDERGROWTH)
        piece = shaded(clumps[kind] if i % 2 else mirrored(clumps[kind]), deep)
        lay(canvas, piece, min(x, 381 - piece.width), foot)

    toned = settled(ragged(canvas), (0.9, 0.88, 0.82), 0.78, roof=120, over=0.5)

    return few(calmed(toward(graded(toned, **SAGE), HAZE, GROVE_HAZE), SPECKS, ALIKE), 22)


def ragged(canvas):
    """The open side broken into leaf clumps, or the cut pictures end on one upright line."""
    pixels = np.asarray(canvas).copy()
    chance = np.random.default_rng(21)
    for row in range(pixels.shape[0]):
        bite = 7 + 5 * np.sin(row / 4.3) + 3 * np.sin(row / 1.9) + chance.integers(-1, 3)
        pixels[row, int(381 - max(bite, 0)):] = 0

    return Image.fromarray(pixels)


def shaded(piece, deep=0.45):
    return lit(piece, (0.98, 0.93, 0.84), 0.78, deep=deep)
