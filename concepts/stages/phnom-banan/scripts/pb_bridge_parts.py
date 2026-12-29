"""Lengths of ChatGPT's painted village bridge (chatgpt/bamboo/bridge-deck.png and bridge-parts.png) to build the Sangker
bridge from: a run of deck, a post, a brace, a rope on a post's head, the raft. A deck is a pale mat to walk on, a row of
round pole ends under it and one dark beam. Every part is cut out of a painting and set together at SCALE of its pixels to
one of the game's; nothing here is drawn."""
from functools import lru_cache

import numpy as np
from PIL import Image

from pb_art import MISSION, cleared
from pb_bamboo import leaning
from pb_bamboo_sheet import SCALE
from pb_bridge_tones import WATER, changed, drowned

# the rows of a deck that are the kit's own tiles, and all of it with the beam that hangs under them
DECK, WHOLE = 8, 15
# the painting's pixels to one of the game's, and how far a strip goes down from the mat's upper edge
DENSE = 12
# the level upper edge of each painted strip, and where its rope lashings begin
STRIPS = ((145, (200, 838, 1268)), (451, (294, 786, 1296)), (757, (233, 858, 1346)))
LASHING = 36
UNDER = 5
# the round pole ends of the painted raft, each cut where it meets the next; some stand a little deeper in the shade
ROUND = ((933, 994), (995, 1048), (1062, 1117), (1117, 1172), (1172, 1238), (1238, 1291), (1291, 1342), (1354, 1410), (1410, 1476))
ROUND_ROWS = 514, 578
# the painted dark where a pole end is missing, laid behind all of them
GAP = 992, 186, 1072, 244
LIGHTS = (1, 0.86, 0.96, 1, 0.78, 0.94, 0.84)
STEP = 4
# whole lengths of the painted posts between two knots, without the mud, the moss and the mending
POSTS = ((60, 136, 146, 672), (237, 104, 321, 472), (590, 252, 676, 612))
BRACES = ((754, 208, 797, 690), (839, 124, 881, 690))
KNOTS = ((1018, 76, 1155, 171), (1250, 228, 1392, 319), (1020, 228, 1156, 379))
RAFT = (920, 454, 1484, 696)
# a post whose head broke off long ago
BROKEN = (588, 29, 677, 460)
# where in a deck its round ends begin, and its beam, which lies so far down in the painted strips
ENDS, BEAM = 3, 10
BEAM_ROWS = 108, 164
SHADE = np.array([44, 40, 32])


@lru_cache
def painting(name):
    return cleared(Image.open(MISSION / f'chatgpt/bamboo/bridge-{name}.png'))


def blank(wide, tall):
    return Image.new('RGBA', (wide * SCALE, tall * SCALE))


def on_grid(picture, tall, dense=DENSE):
    """a cut of the deck, a whole number of the game's pixels wide"""
    return picture.resize((max(1, round(picture.width / dense)) * SCALE, tall * SCALE), Image.LANCZOS)


@lru_cache
def pole_ends():
    top, foot = ROUND_ROWS
    tall = BEAM - ENDS

    return [on_grid(painting('parts').crop((left, top, right, foot)), tall, (foot - top) / tall) for left, right in ROUND]


def lit(picture, light):
    values = np.asarray(picture).astype(float)
    values[..., :3] *= light

    return Image.fromarray(values.round().astype(np.uint8))


def row_dark(wide):
    return painting('deck').crop(GAP).resize((wide, WHOLE * SCALE // 2))


def row_of_ends(wide, first):
    """round pole ends side by side, never the same one twice running, and which one comes next"""
    out, x, one = painting('deck').crop(GAP).resize((wide, (BEAM - ENDS) * SCALE)), 0, first
    while x < wide:
        end = lit(pole_ends()[one * STEP % len(ROUND)], LIGHTS[one % len(LIGHTS)])
        out.alpha_composite(end.crop((0, 0, min(end.width, wide - x), end.height)), (x, 0))
        x, one = x + end.width, one + 1

    return out, one


@lru_cache
def lengths():
    """the lengths of deck from one lashing to the next, each beginning with its rope"""
    out, one = [], 0
    for top, ropes in STRIPS:
        for left, right in zip(ropes, ropes[1:]):
            strip = lambda first, last, edge=right, top=top, left=left: painting('deck').crop((left, top + first, edge, top + last))
            mat = on_grid(strip(0, 36), ENDS)
            ends, one = row_of_ends(mat.width, one)
            piece = Image.new('RGBA', (mat.width, WHOLE * SCALE))
            piece.paste(row_dark(mat.width), (0, SCALE))
            # where the painted mat is broken through, the walk goes on over another length of it
            piece.alpha_composite(mat, (UNDER * SCALE, 0))
            piece.alpha_composite(mat, (0, 0))
            piece.paste(ends, (0, ENDS * SCALE))
            piece.paste(on_grid(strip(*BEAM_ROWS), WHOLE - BEAM), (0, BEAM * SCALE))
            piece.alpha_composite(on_grid(strip(0, WHOLE * DENSE, left + LASHING), WHOLE), (0, 0))
            out.append(piece)

    return out


def deck_run(wide, order=(0, 3, 5, 1, 4, 2, 5, 0, 3, 4, 1, 2)):
    """a run of deck `wide` game pixels long; a rope lies over each place where two lengths meet"""
    out, x = blank(wide, WHOLE), 0
    for one in np.resize(order, 200):
        if x >= out.width:
            break
        out.paste(lengths()[one], (x, 0))
        x += lengths()[one].width

    return out


def post_run(thick, tall, turned=False):
    """a post `thick` and `tall` game pixels, of the painted posts' lengths, which meet at their knots"""
    wide = round(thick * SCALE)
    out, y, one = Image.new('RGBA', (wide, tall * SCALE)), 0, 2 if turned else 0
    while y < out.height:
        piece = painting('parts').crop(POSTS[one % len(POSTS)])
        piece = piece.resize((wide, round(piece.height * wide / piece.width)), Image.LANCZOS)
        out.paste(piece, (0, y))
        y, one = y + piece.height, one + 1

    return out


def crossed_rope(one=0):
    """a rope on the head of a post"""
    knot = painting('parts').crop(KNOTS[one % len(KNOTS)])

    return knot.resize((round(knot.width * 0.56), round(knot.height * 0.56)), Image.LANCZOS)


def brace(sheet, start, end, thick=2.6, one=0):
    """a thin pole from one spot of the sheet to another, both in game pixels"""
    pole = painting('parts').crop(BRACES[one % len(BRACES)])
    thin = pole.resize((round(thick * SCALE), round(pole.height * thick * SCALE / pole.width)), Image.LANCZOS)
    long = np.hypot(end[0] - start[0], end[1] - start[1]) * SCALE
    lying = Image.new('RGBA', (thin.width, thin.height * (int(long // thin.height) + 1)))
    for y in range(0, lying.height, thin.height):
        lying.paste(thin, (0, y))
    piece, spot = leaning(lying, np.array(start) * SCALE, np.array(end) * SCALE)
    layer = Image.new('RGBA', sheet.size)
    layer.paste(piece, spot)
    sheet.alpha_composite(layer)


def broken_post(thick, tall):
    """a post left standing alone, broken at its head and drowned at its foot"""
    head = painting('parts').crop(BROKEN)
    head = head.resize((thick * SCALE, round(head.height * thick * SCALE / head.width)), Image.LANCZOS)
    out = Image.new('RGBA', (thick * SCALE, tall * SCALE))
    out.paste(post_run(thick, tall), (0, 0))
    out.paste(head, (0, 0))

    return out


def raft(wide, tall):
    return painting('parts').crop(RAFT).resize((wide * SCALE, tall * SCALE), Image.LANCZOS)


def weathered(colours, light=1.0):
    """sun and rain take a little of the painted gold away"""
    grey = colours @ np.array([0.3, 0.59, 0.11])

    return (colours * 0.62 + grey[:, None] * np.array([1.06, 1.0, 0.8]) * 0.38) * light


def deck_tones(values, walk=0):
    """a run of deck whose walked row is `walk`: the mat is the brightest line, the beam lies in the shade"""
    rows = np.arange(len(values))[:, None] - walk
    solid = values[..., 3] > 0
    out = values
    for where, light in ((rows < ENDS, 1.03), ((rows >= ENDS) & (rows < BEAM), 0.86), (rows >= BEAM, 0.74)):
        out = changed(out, solid & where, lambda colours, light=light: weathered(colours, light))

    return out


def held_tones(values, world_row=None, last=None):
    """posts and braces stand in the deck's shade, and are the river's own teal under its line"""
    solid = values[..., 3] > 0
    out = changed(values, solid, lambda colours: weathered(colours, 0.6) + SHADE * 0.24)
    if world_row is None:
        return out

    wave = (np.sin(np.arange(values.shape[1]) * 0.9) * 1.2).round()
    rows = np.arange(len(values))[:, None]
    wet = solid & (rows > WATER - 4 - world_row + wave) & (rows < (last or len(values)))

    return changed(out, wet, drowned)
