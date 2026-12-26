"""The broken sluice of Baray's Edge, whole out of its painting (../chatgpt/sluice.png): two old laterite pillars
that stand down in the lake, their broken lotus lintel, and the fallen leaf still wedged between them."""
import numpy as np
from PIL import Image

import np_zone_edge_age as age
import np_zone_edge_firm as firm
import np_zone_edge_stone as stones
from np_art import graded, painting, trimmed
from np_settle import settled
from np_zone_edge_kit import blank, drawn
from np_zone_edge_ledge import ledged

# the painting's width that keeps the lintel's three lotus flowers whole
WIDTH = 150
LINTEL = [(31, 8, 104, 33), (78, 33, 94, 47)]
# the box the leaf lies aslant in: a leaf of four planks with a painting of its own hangs there, behind the pillars
LEAF = (34, 47, 106, 110)
PLANKS_WIDE, PLANKS_AT = 88, (28, 51)
# from this column on it lies before the second pillar, down to the row its wedges begin at
WEDGED, WEDGES = 60, 96
HONEY = dict(multiply=(0.74, 0.83, 0.86), saturation=0.5)
OLD_WOOD = dict(multiply=(0.86, 0.92, 0.83), saturation=0.6)
MOSS = dict(multiply=(0.74, 0.76, 0.76), saturation=0.7)
# the row the lintel is walked on
WALK = 10


def painted():
    return np.asarray(trimmed(drawn('sluice', WIDTH, 40)))


def carved(pixels):
    """The lintel in its two broken pieces and the chips under the break: (left, top, right, foot) of each."""
    inside = np.zeros(pixels.shape[:2], bool)
    for left, top, right, foot in LINTEL:
        inside[top:foot, left:right] = True

    return inside & (pixels[..., 3] > 0)


def mossy(pixels):
    red, green, blue = (pixels[..., i].astype(float) for i in range(3))

    return (pixels[..., 3] > 0) & (green > red * 0.68) & (green > blue * 1.6)


def wooden(pixels):
    left, top, right, foot = LEAF
    inside = np.zeros(pixels.shape[:2], bool)
    rows, columns = np.mgrid[:pixels.shape[0], :pixels.shape[1]]
    slope = (columns - left) * 0.43
    inside[(rows > top + slope - 2) & (rows < top + slope + 31) & (columns >= left) & (columns < right) & (rows < foot)] = True

    return inside & (pixels[..., 3] > 0)


def laid(pixels, mask, how):
    pixels[mask] = np.asarray(graded(Image.fromarray(pixels), **how))[mask]


# the low bar of silt, stones and weed the channel's water ends on, a stretch of the painted beds (`rework/e-beds`)
BAR = (45, 122, 98, 151)
SOAKED = dict(multiply=(0.52, 0.52, 0.42), saturation=0.8)
# how many of its last rows are washed away, column by column
WASHED = [0, 1, 1, 2, 3, 3, 2, 1, 0, 0, 1, 2, 4, 5, 4, 3, 1, 1]


def sill():
    pixels = np.asarray(graded(stones.cut('e-beds', 384).crop(BAR), **SOAKED)).copy()
    rows, columns = np.mgrid[:pixels.shape[0], :pixels.shape[1]]
    ends = np.minimum(columns, pixels.shape[1] - 1 - columns)
    washed = np.resize(WASHED, pixels.shape[1])[None] + np.clip(5 - ends, 0, 5)
    pixels[rows >= pixels.shape[0] - washed] = 0
    # both its ends run out flat, a pebble's height at a time
    pixels[rows < pixels.shape[0] - 7 - np.maximum(ends - 1, 0) // 2 * 3] = 0

    return settled(Image.fromarray(pixels), 0.03)


def planks():
    """The fallen leaf (`rework/ed-gate-leaf`): four planks with their seams, two cross bars and a hole broken in."""
    leaf = trimmed(painting(str(stones.REWORK / 'ed-gate-leaf.png'), width=PLANKS_WIDE, colours=32))

    return settled(graded(leaf, **OLD_WOOD), 0.03)


def hung(gate, leaf):
    """The gate with the planks in place of the painted leaf: its foot stays wedged against the second pillar."""
    rows, columns = np.mgrid[:gate.shape[0], :gate.shape[1]]
    gate[leaf & ((rows < WEDGES) & (columns < 98) | (columns < 92))] = 0
    canvas = blank(gate.shape[1], gate.shape[0])
    canvas.alpha_composite(planks(), PLANKS_AT)
    new = np.asarray(canvas)
    seen = (new[..., 3] > 0) & ((gate[..., 3] == 0) | (columns >= WEDGED) & (rows < WEDGES))
    gate[seen] = new[seen]

    return Image.fromarray(gate)


def sluice():
    pixels = painted().copy()
    lintel, leaf = carved(pixels), wooden(pixels)
    rows = np.arange(pixels.shape[0])[:, None] * np.ones(pixels.shape[1], int)
    # the pillars' own rows on the screen: their caps stand in the sun, their feet in the lake
    old = firm.firmed(pixels, age.aged(pixels, stones.joined, rows, rows + 184 - 80 - WALK), pixels.shape[0] - 18)
    laid(pixels, lintel, HONEY)
    old[lintel] = pixels[lintel]
    laid(old, mossy(old), MOSS)

    return ledged(hung(old, leaf))

