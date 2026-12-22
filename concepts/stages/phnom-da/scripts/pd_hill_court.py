"""The Tower's Court: the gold sky and the drowned country under it."""
import random

import numpy as np

from pd_art import graded, painting
from pd_hill_kit import canvas, fewer_colours, flipped, hazed, picture_of, rgba
from pd_hill_pieces import piece
from pd_hill_water import drowned

GOLD_AIR = (226, 198, 150)
SLATE_AIR = (120, 138, 156)


def sky_gold():
    """The plate, 0.03. The second seed: its gold is one clear break low on the left."""
    return painting('sky-gold-b', 504, 64, keyed=False).convert('RGB')


def summit_far(width=470):
    """0.08. Water to the edge of the world, gold on the left and the cloud's shade on the right,
    two wooded rises left dry, palm heads and a few roofs."""
    down = 46
    sheet = painting('summit-far', 504, 40)
    scene = canvas(width)
    scene.alpha_composite(sheet.crop((0, 0, width, 216 - down)), (0, down))
    pixels = rgba(scene)
    dark = pixels[..., :3].sum(-1) < 190
    pixels[..., :3][dark] = pixels[..., :3][dark] * 0.6 + np.array((92, 88, 84)) * 0.4
    x = np.arange(width)[None, :, None] / width
    pixels[..., :3] += (np.array(GOLD_AIR) - pixels[..., :3]) * 0.14 * (1 - x)

    scene = picture_of(pixels)
    rng = random.Random(5)
    for name, x, foot, sink, flip in (('house-long', 118, 142, 9, False),
                                      ('house-small', 150, 143, 6, False),
                                      ('house-tall', 322, 144, 10, True),
                                      ('house-long', 352, 146, 9, True)):
        roof = hazed(graded(piece(name, 78, rest=4), (0.86, 0.72, 0.6), 0.8), SLATE_AIR, 0.2)
        drowned(scene, flipped(roof) if flip else roof, x, foot, rng, sink, share=0.4)

    return fewer_colours(scene, 64)


def lit_left(picture, colour=(255, 214, 126), amount=0.55, deep=2):
    """The low sun on every edge open to the left, two pixels deep, the second fainter."""
    pixels = rgba(picture)
    solid = pixels[..., 3] > 0
    open_left = solid & ~np.pad(solid, ((0, 0), (1, 0)))[:, :-1]
    for step in range(deep):
        edge = np.roll(open_left, step, 1) & solid
        pixels[edge, :3] += (np.array(colour, float) - pixels[edge, :3]) * amount / (step + 1)

    return picture_of(pixels)
