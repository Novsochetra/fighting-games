"""Lengths of ChatGPT's painted old bamboo (chatgpt/bamboo) to build the Sangker bridge from: a run of deck, a post, a
brace, a turn of rope. Every part is cut out of a painting and set together at SCALE of its pixels to one of the game's;
nothing here is drawn."""
from functools import lru_cache

import numpy as np
from PIL import Image

from pb_bamboo import things
from pb_bamboo_sheet import SCALE

DECK = 8
ROPE_LIGHT = 1.4
# clean lengths of the painted stage and perch between the heads of their posts, as (painting, thing, left, right)
TOPS = ((1, 0, 112, 700), (1, 0, 778, 1340), (1, 1, 92, 380))
UNDERS = ((1, 0, 118, 382), (1, 0, 458, 700), (1, 0, 778, 1016), (1, 0, 1096, 1340), (1, 1, 92, 380))
# the stage's bright pole without the line round it, as one walks on it, and the dark one under it
POLE, BEARER = (7, 47), (48, 73)


@lru_cache
def cut(number):
    return things(number)


def flipped(picture):
    return picture.transpose(Image.FLIP_LEFT_RIGHT)


def tall_post():
    """the tall post between its open head and its mossy foot"""
    post = max(cut(3), key=lambda piece: piece.height)

    return post.crop((5, 24, post.width - 5, 800))


def lengths(rows, places, tall):
    """painted lengths of one pole, each also turned about"""
    top, foot = rows
    out = []
    for number, thing, left, right in places:
        piece = cut(number)[thing].crop((left, top, right, foot))
        out.append(piece.resize((piece.width, tall), Image.LANCZOS))

    return [*out, *map(flipped, out)]


def joined(pieces, wide, order):
    """pieces end to end until `wide`; gives back the run and where they meet"""
    out, x, meets = Image.new('RGBA', (wide, pieces[0].height)), 0, []
    for one in np.resize(order, 200):
        if x >= wide:
            break
        out.paste(pieces[one], (x, 0))
        meets.append(x)
        x += pieces[one].width

    return out, meets


def rope():
    """one turn of the rope that holds the painted bundle, with its loose ends"""
    bundle = next(piece for piece in cut(3) if piece.width in range(600, 660))
    out = Image.new('RGBA', (60, 135))
    out.alpha_composite(bundle.crop((144, 2, 186, 82)), (9, 0))
    out.alpha_composite(bundle.crop((144, 160, 186, 215)), (9, 78))

    return out


def deck_run(wide, order=(0, 4, 2, 1, 5, 3)):
    """a run of deck `wide` game pixels long, its two poles roped where lengths meet: the deck, and the rope under it"""
    size = wide * SCALE
    top, meets = joined(lengths(POLE, TOPS, 48), size, order)
    under, _ = joined(lengths(BEARER, UNDERS, 32), size, (3, 0, 9, 4, 6, 2, 5))
    out = Image.new('RGBA', (size, DECK * SCALE + 60))
    out.alpha_composite(under, (0, 48))
    out.alpha_composite(top, (0, 0))
    turn = rope()
    for x in meets:
        out.alpha_composite(turn, (min(max(0, x - 30), size - 60), 0))

    return out


def post_run(thick, tall, turned=False):
    """a post `thick` and `tall` game pixels, of the tall painted post's lengths"""
    post = tall_post()
    if turned:
        post = post.transpose(Image.ROTATE_180)
    wide = round(thick * SCALE)
    piece = post.resize((wide, round(post.height * wide / post.width)), Image.LANCZOS)
    out = Image.new('RGBA', (wide, tall * SCALE))
    for i, y in enumerate(range(0, out.height, piece.height)):
        out.paste(flipped(piece) if i % 2 else piece, (0, y))

    return out


def crossed_rope():
    """the rope on the head of a painted post, a little paler than what it holds"""
    values = np.asarray(cut(1)[0].crop((1014, 40, 1092, 112))).astype(float)
    values[..., :3] *= ROPE_LIGHT

    return Image.fromarray(values.clip(0, 255).round().astype(np.uint8))


def blank(wide, tall):
    return Image.new('RGBA', (wide * SCALE, tall * SCALE))
