"""What stands and floats on the open water: the drowned causeway's columns, a dead tree, a fishing boat,
lotus and reeds, each with its waterline and its own broken reflection."""
from functools import lru_cache

import numpy as np

from bm_art import graded, onto, pieces, shrunk, snapped, trimmed, without_specks
from bm_inks import LEAF, LOTUS, inks
from bm_pieces import WEIGHTS
from bm_scene_crossing_parts import WATERS, aired, clear, lay, parts_of, picture, recast, strokes

READ = dict(dark=22, light=205, steps=(1, 7), leaf=(0, 6), green='moss', least=3)


@lru_cache
def painted_things():
    """The near painting's things over its waterline, left to right, without its lion and its tower."""
    found = pieces(snapped('moat-near').crop((0, 0, 432, 196)), join=1)
    ordered = sorted(found, key=lambda item: item[0][0])

    return [picture for (left, *_), picture in ordered if not 180 < left < 226]


def column(number):
    return recast(painted_things()[number], **READ)


def dead_tree():
    return recast(painted_things()[3], **{**READ, 'steps': (1, 6)})


def boat():
    return onto(graded(painted_things()[4], (1.08, 1.06, 0.9), 1.25, 6), inks('old_timber', 'tarp', 'bamboo', zone='moat'))


def slab():
    return recast(painted_things()[6], **READ)


@lru_cache
def lotus_cut():
    """The lotus sheet's things above their painted water dashes."""
    out = []
    for _, piece in pieces(snapped('moat-lotus-r2'), join=1):
        rgb, solid = parts_of(piece)
        red, green, blue = np.moveaxis(rgb, -1, 0)
        out.append(without_specks(picture(rgb, solid & ~((blue > green - 6) & (green > red + 40))), 6))

    return out


def lotus(number, size=1.0):
    """0 to 2 leaves on their stalks, 3 the open flower, 5 the bud, 6 a leaf that floats."""
    piece = lotus_cut()[number]
    rgb, solid = parts_of(piece)
    light = np.clip((rgb @ WEIGHTS - 24) / 150, 0, 1)
    ramp = LEAF['moat'][(light * 5.2).round().astype(int)]
    flower = LOTUS[(np.clip(rgb @ WEIGHTS / 235, 0, 1) * 5).round().astype(int)]
    pale = (rgb[..., 0] > rgb[..., 1] - 14) & (rgb @ WEIGHTS > 60)

    whole = picture(np.where(pale[..., None] & (number in (3, 5)), flower, ramp), solid)

    return whole if size == 1 else shrunk(whole, height=round(whole.height * size))


def reeds(tall=1.0, turned=False):
    cut = recast(lotus_cut()[7].crop((42, 0, 67, 27)), **{**READ, 'green': 'leaf', 'light': 120})
    piece = trimmed(without_specks(cut, 8))
    piece = piece if tall == 1 else shrunk(piece, height=round(piece.height * tall))

    return piece.transpose(0) if turned else piece


def afloat(canvas, piece, x, row, haze=0.0, seed=1, deep=0.55, flip=False):
    """`piece` with its foot in the water on `row`: under it the same upside down, broken by ripples and
    going out with depth, and a bright torn line where the water meets it."""
    piece = piece.transpose(0) if flip else piece
    shown = aired(piece, haze) if haze else piece
    rgb, solid = parts_of(piece)
    # what is far lies shorter on the water than what is close by
    tall = min(canvas.height - row - 1, int(piece.height * deep), 40)
    if tall > 0:
        random = np.random.default_rng(seed)
        source = np.clip(piece.height - 1 - (np.arange(tall) / deep).astype(int), 0, piece.height - 1)
        slip = (random.uniform(-1, 1, tall) * (0.8 + np.arange(tall) / 12)).round().astype(int)
        columns = np.arange(piece.width)[None] + slip[:, None]
        inside = (columns >= 0) & (columns < piece.width)
        columns = columns.clip(0, piece.width - 1)
        seen = solid[source[:, None], columns] & inside
        tones = np.clip(rgb[source[:, None], columns] @ WEIGHTS / 255 * 4 + 0.8, 1, 5).round().astype(int)
        seen &= random.uniform(0, 1, tall)[:, None] > np.arange(tall)[:, None] / tall * 0.75
        for line, start, end in strokes(piece.width, (0, tall), seed, long=(4, 12), gap=(12, 40)):
            seen[line, max(0, start):max(0, end)] = False

        lay(canvas, picture(WATERS[tones], seen), x, row + tall)

    lay(canvas, shown, x, row)
    foot = np.nonzero(solid[-3:].any(0))[0]
    if len(foot):
        line = clear(piece.width + 8, 2)
        pixels = np.asarray(line).copy()
        for line, tone in ((0, 6), (1, 5)):
            for _, start, end in strokes(foot.max() - foot.min() + 9, (0, 1), seed + line * 3, (6, 22), (3, 9 + line * 14)):
                pixels[line, foot.min() + max(0, start):foot.min() + max(0, end)] = (*WATERS[tone], 255)

        lay(canvas, picture(pixels[..., :3].astype(float), pixels[..., 3] > 0), x - 4, row + 1)

    return canvas
