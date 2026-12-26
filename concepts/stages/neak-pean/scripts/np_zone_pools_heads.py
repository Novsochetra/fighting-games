"""The holy heads that pour the four waters: the elephant, the lion and the horse from `o-pedestals`, the ox
from `spout-ox` in their stone and moss, each in its own frame.
"""
import numpy as np

from np_art import MISSION, graded, painting, pieces
from np_layers_temple_kit import image, light_of, pixels
from np_settle import settled

CARVED, OX = MISSION / 'chatgpt/rework/o-pedestals.png', MISSION / 'chatgpt/spout-ox.png'
# the paintings' widths: the elephant's frame has to stand between the vault and the wall's corner
HEADS_WIDE, OX_WIDE = 226, 71
HEADS = ('elephant', 'lion', 'horse')
# how light and how strong the painter's stone stands beside the pools' own
TONE, STRENGTH = (0.92, 0.93, 0.88), 0.86
# what has lost its blue is moss, not stone
MOSS_BLUE = 0.645
# the painter's lines are a cold black; the garden's own joints are never darker than this
JOINT = (30, 26, 21)


def grown(values):
    return (values[..., 3] > 0) & (values[..., 2] < values[..., 1] * MOSS_BLUE)


def in_stone_of(piece, others):
    """The piece in the others' stone and moss, each pixel as light as it was."""
    values = pixels(piece)
    solid = values[..., 3] > 0
    paint = np.concatenate([pixels(other).reshape(-1, 4) for other in others])
    for mine, theirs in ((solid & ~grown(values), ~grown(paint)), (grown(values), grown(paint))):
        inks = np.unique(paint[theirs & (paint[:, 3] > 0)][:, :3], axis=0)
        away = np.abs(light_of(values[mine].astype(float))[:, None] - light_of(inks.astype(float))[None])
        values[mine, :3] = inks[away.argmin(axis=1)]

    return image(values)


def in_garden_stone(piece):
    values = pixels(settled(graded(piece, multiply=TONE, saturation=STRENGTH), 0.025))
    solid = values[..., 3] > 0
    values[solid & (light_of(values.astype(float)) < light_of(np.array(JOINT, float))), :3] = JOINT

    return image(values)


def layers():
    found = pieces(painting(CARVED, width=HEADS_WIDE, colours=32), gap=2, smallest=60, rows=True)[:len(HEADS)]
    ox = pieces(painting(OX, width=OX_WIDE, colours=28), gap=2, smallest=60)[0]
    heads = dict(zip((*HEADS, 'ox'), (*found, in_stone_of(ox, found))))

    return {f'dress/pool-{name}': in_garden_stone(head) for name, head in heads.items()}
