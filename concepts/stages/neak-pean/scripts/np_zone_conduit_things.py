"""What stands about on the Conduit's floors, into dress/cz-*, each from a painting and in the light its
place has: the drowned bell in its sling, the jars to hide behind, the fallen courses, the pillars, the
broken blocks in the basins and the fine roots that hang through the broken roof.
"""
from functools import partial
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from np_art import painting
from np_settle import settled
from np_zone_conduit_carved import drowned, under_water
from np_zone_conduit_cells import art, few
from np_zone_conduit_roots import ROOTS, root
from np_zone_conduit_tone import toned
from np_zone_conduit_vault import untinted
from np_zone_conduit_wall import source

COLOURS = 48
GEAR = Path.home() / 'ComfyUI-Shared/output/neak-pean/np-hoist-gear_00001_.png'
# drain-wall was painted all in jade; what is cut from it for the road is old grey stone in that light
GREEN_KEPT = 0.5


def laid(canvas, piece, left, top):
    tall, wide = piece.shape[:2]
    solid = piece[..., 3] > 0
    canvas[top:top + tall, left:left + wide][solid] = piece[solid]


def greyed(pixels, kept=GREEN_KEPT):
    out = pixels.astype(float)
    grey = (out[..., :3] @ (0.3, 0.59, 0.11))[..., None]
    out[..., :3] = grey + (out[..., :3] - grey) * kept

    return out.round().astype(np.uint8)


# the old jar of e-things at its own grain, the clay one that lies on its side cut a good deal smaller
JAR_WIDE, JAR = 235, (5, 94, 47, 146)
LYING_WIDE, LYING = 340, (130, 46, 167, 80)
BOWL = (53, 121, 89, 146)
# the great jar's right side is turned from the day, but the water throws some of it back
JAR_LIGHT, THROWN_BACK = 0.6, 0.16


def cut(name, width, box):
    left, top, right, foot = box
    piece = art(name, width, 48)[top:foot, left:right]
    solid = piece[..., 3] > 0

    return piece[solid.any(1)][:, solid.any(0)]


def cover():
    """The drain's great water jar, chipped and stained, a broken one behind it and a smaller one toppled before
    its foot. A raider crouches behind the three. Their feet are in the basin's water."""
    out = np.zeros((44, 66, 4), np.uint8)
    turned = JAR_LIGHT + THROWN_BACK * np.linspace(-1, 1, JAR[2] - JAR[0]).clip(0)[None]
    for box, left, light in ((BOWL, 0, 0.44), (JAR, 13, turned)):
        clay = cut('e-things', JAR_WIDE, box)
        laid(out, toned(greyed(untinted(clay), 0.75), light if box is BOWL else light[:, :clay.shape[1]]), left, 44 - clay.shape[0])

    lying = cut('drowned-things', LYING_WIDE, LYING)
    laid(out, toned(lying, 0.4), 66 - lying.shape[1], 44 - lying.shape[0])

    return under_water(out, 5, 0.45)


def bell():
    """Under the boardwalk on the diggers' own rope, its mouth still in the water."""
    piece = untinted(drowned(7))
    out = np.zeros((62, piece.shape[1], 4), np.uint8)
    rope = few(np.asarray(painting(str(GEAR), None, 256)), 32)[4:18, 154:158]
    laid(out, rope, piece.shape[1] // 2 - 1, 0)
    laid(out, piece, 0, 62 - piece.shape[0])

    return under_water(toned(out, 0.44), 10, 0.5)


def heap():
    """The courses that came down with the landing's roof, by their own outline in drain-wall."""
    corners = [(89, 95), (92, 89), (114, 102), (118, 111), (127, 103), (134, 104), (136, 119), (141, 121), (144, 124), (145, 134),
               (142, 139), (144, 144), (141, 147), (141, 160), (91, 160), (90, 151), (92, 149), (90, 145), (92, 138), (90, 134),
               (90, 125), (93, 121), (94, 109), (98, 105), (92, 100)]
    mask = Image.new('L', (60, 75))
    ImageDraw.Draw(mask).polygon([(x - 88, y - 88) for x, y in corners], fill=255)
    piece = np.asarray(source().crop((88, 88, 148, 163))).copy()
    piece[np.asarray(mask) == 0] = 0

    return toned(greyed(piece), 0.62)


def pillar():
    """A whole pillar with the corbels it carries; the wall between them is left out."""
    piece = np.asarray(source().crop((133, 12, 176, 163))).copy()
    columns, rows = np.arange(piece.shape[1]), np.arange(piece.shape[0])
    reach = np.interp(rows, [0, 8, 9, 18, 19, 24], [19, 19, 13, 13, 10, 10])[:, None]
    corbels = (np.abs(columns - 21.5) < reach) & (rows[:, None] < 24)
    piece[~(corbels | ((columns >= 13) & (columns < 31)))] = 0

    return toned(greyed(untinted(piece)), 0.4)


# two of the six broken blocks of laterite of e-things, that lie in the basins: a low flat one, and one with
# its shoulder knocked off
BLOCKS = {'cz-block-a': (165, 125, 192, 135), 'cz-block-b': (199, 124, 225, 143)}


def block(box):
    return under_water(toned(greyed(untinted(cut('e-things', JAR_WIDE, box)), 0.85), 0.4), 4, 0.45)


PIECES = {'cz-cover': cover, 'cz-bell': bell, 'cz-heap': heap, 'cz-pillar': pillar,
          **{name: partial(block, box) for name, box in BLOCKS.items()},
          **{name: partial(root, name) for name in ROOTS}}


def trimmed(pixels):
    piece = Image.fromarray(pixels)

    return piece.crop(piece.getbbox())


def build():
    return {name: settled(Image.fromarray(few(np.asarray(trimmed(made())), COLOURS))) for name, made in PIECES.items()}
