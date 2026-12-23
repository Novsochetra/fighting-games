"""What stands in the moat between the far shore and the road (`moat-isles`, drift 0.3, 820 wide): the
stumps of the old side road, a drowned tree, the palm islet and the raiders' covered boat, each with its
own light and its own reflection. Their water lies over the camp's floor, so none seems to stand on it."""
import numpy as np
from PIL import Image

from bm_art import (
    graded, onto, palette_of, rimmed, shrunk, snapped, toward, trimmed, without_purple, without_specks,
)
from bm_kit_matter import noise
from bm_light import olive_leaves
from bm_scene_causeway_forest import LEAF, TRUNK
from bm_scene_causeway_temple import light_of, onto_ramp
from bm_scene_causeway_wrecks import broken_off, covered_boat, toppled

WIDE, TALL = 820, 216
AIR = (182, 216, 202)
CREAM = (250, 240, 200)
DEEP = np.array([74, 138, 142])
LIT = np.array([240, 240, 205])

# where each stands in the `moat-near` painting, over its water
NEAR = dict(stump_a=(3, 170, 38, 197), stump_c=(82, 170, 118, 197),
            tree=(121, 80, 188, 197), palms=(316, 30, 409, 197))


def cut(name):
    left, top, right, bottom = NEAR[name]
    piece = np.asarray(snapped('moat-near').crop((left, top, right, bottom))).copy()
    # the boat's bow reaches under the palms' fronds
    if name == 'palms':
        piece[128:, :22] = 0
        piece[110:, 72:] = 0

    alone = trimmed(without_specks(Image.fromarray(piece), 30))

    return fronds(alone) if name == 'palms' else alone


def fronds(piece):
    """The palms' painting has plum in its shade: its leaves in the morning's own greens, by their light."""
    pixels = np.asarray(piece).copy()
    light, row = light_of(pixels), np.arange(piece.height)[:, None]
    red, green, blue = [pixels[..., i].astype(int) for i in range(3)]
    stem = (light > 118) & (np.abs(red - blue) < 60) & (row > 78)
    out = onto_ramp(light, LEAF, 14, 140)
    out[stem] = onto_ramp(light, TRUNK, 90, 210)[stem]
    pixels[..., :3] = np.where((row < 128)[..., None], out, pixels[..., :3])
    pixels[pixels[..., 3] == 0] = 0

    return Image.fromarray(pixels)


def aired(piece, share, width):
    """A piece as it looks from across the water: its own colours, paler, its light on the left."""
    clean = without_purple(olive_leaves(piece))
    small = shrunk(onto(clean, palette_of([clean], 22)), width=width)
    pale = toward(graded(small, multiply=(1.12, 1.12, 1.06), saturation=1.1, lift=8), AIR, share)

    return without_specks(rimmed(pale, CREAM, 0.4), 3)


def upside_down(piece, share=0.5, squash=0.62):
    """Its reflection: turned over, flatter, bent row by row and gone after a while."""
    pixels = np.asarray(piece)[::-1]
    rows = max(3, int(piece.height * squash))
    rows = min(rows, 26)
    out = np.zeros((rows, piece.width + 8, 4), np.uint8)
    for row in range(rows):
        source = pixels[min(piece.height - 1, int(row / squash))]
        shift = 4 + int(round(np.sin(row * 1.7) * (0.4 + row * 0.09)))
        line = np.zeros((piece.width + 8, 4))
        line[shift:shift + piece.width] = source
        solid = line[:, 3] > 0
        gone = noise((piece.width + 8, 40), (9, 1.5), 5)[row] > 1.05 - row / rows * 1.1
        colour = line[:, :3] * (1 - share) + DEEP * share
        out[row, solid & ~gone, :3] = colour[solid & ~gone]
        out[row, solid & ~gone, 3] = 255

    return Image.fromarray(out)


def afloat(out, piece, left, line):
    """The piece on the water's row `line`, its reflection under it and a line of light between."""
    mirrored = upside_down(piece)
    out.alpha_composite(mirrored, (left - 4, line + 1))
    out.alpha_composite(piece, (left, line + 1 - piece.height))
    pixels = np.asarray(out).copy()
    foot = np.flatnonzero(np.asarray(piece)[-2:, :, 3].any(0))
    for x in range(left + foot[0] - 3, left + foot[-1] + 4):
        if (x * 7) % 11 > 2 and 0 <= x < out.width:
            pixels[line + 1, x] = (*LIT, 255)

    return Image.fromarray(pixels)


def laid_out():
    """(piece, its left, the row of its waterline), the farthest first."""
    small = lambda name, share, width: aired(cut(name), share, width)

    return [
        (small('stump_a', 0.4, 15), 238, 161),
        (broken_off(small('stump_c', 0.38, 17)), 284, 164),
        # it crosses the open breach as he does, and is seen whole there
        (covered_boat(), 316, 163),
        # low enough that its twigs never stand out of the last naga's heads, and never behind the camp's fire
        (small('tree', 0.3, 30), 396, 164),
        (toppled(), 560, 168),
        (small('palms', 0.2, 58), 716, 168),
    ]


def isles():
    out = Image.new('RGBA', (WIDE, TALL))
    for piece, left, line in laid_out():
        out = afloat(out, piece, left, line)

    return onto(out, palette_of([out], 44))
