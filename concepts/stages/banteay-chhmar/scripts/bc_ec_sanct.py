"""The sanctuary's pieces (`sa-`): pale honey stone, the two gongs on their frames, the great
drum, lotus pedestals, the west gate's posts, braziers and the offerings left by the walls.
"""
import numpy as np
from PIL import Image

from bc_art import trimmed
from bc_ec_common import candle_group, fire_piece, painted
from bc_ec_lib import Brush, blank, cut, given, reramp, rows_of, small
from bc_ec_stone import lotus_bud

SWING = (0, 2, 3, 2, 0, -2, -3, -2)


def honey(name, index, scale):
    return reramp(small(cut(name, index), scale, 16), 'honey')


def disc_mask(width, height, centre, radius):
    ys, xs = np.mgrid[0:height, 0:width]

    return (xs - centre[0]) ** 2 + (ys - centre[1]) ** 2 <= radius * radius


def cords(size, centre, radius, offset):
    """The two cords from the top beam to the swinging disc."""
    brush = Brush(size[0], size[1], 'rope', 3)
    x, top = centre[0], centre[1] - radius
    for side in (-1, 1):
        brush.line([(x + side * radius * 2 // 3, top - 9), (x + side * radius // 2 + offset, top + 2)],
                   3 if side < 0 else 2)

    return brush.image


def gong(index, scale, centre, radius):
    """A gong whose disc swings a few pixels on its cords, the frame still. `centre` and
    `radius` are the disc's on the painting's own pixels."""
    whole = small(cut('sanct-props-r2b', index), scale, 20)
    centre = (round(centre[0] * scale), round(centre[1] * scale))
    radius = round(radius * scale)
    values = np.asarray(whole)
    disc = disc_mask(whole.width, whole.height, centre, radius)
    hung = disc_mask(whole.width, whole.height, (centre[0], centre[1] - radius - 5), radius * 2 // 3)
    hung &= values[..., 0].astype(int) + values[..., 1] > 200
    frame = np.where((disc | hung)[..., None], 0, values).astype(np.uint8)
    face = Image.fromarray(np.where(disc[..., None], values, 0).astype(np.uint8), 'RGBA')
    frames = []
    for offset in SWING:
        picture = Image.fromarray(frame, 'RGBA')
        picture.alpha_composite(cords(whole.size, centre, radius, offset))
        picture.alpha_composite(face.crop((-offset, 0, face.width - offset, face.height)))
        frames.append(picture)

    return {'frames': frames, 'period': 9}


def gate_post():
    """A post of the west gate: a gallery pillar cut again in honey stone, a lotus bud on top."""
    shaft = reramp(small(given('gallery-vault').crop((10, 55, 44, 134)), 0.72, 16), 'honey')
    bud = lotus_bud('honey')
    canvas = blank(max(shaft.width, bud.width), shaft.height + bud.height - 1)
    canvas.alpha_composite(shaft, ((canvas.width - shaft.width) // 2, bud.height - 1))
    canvas.alpha_composite(bud, ((canvas.width - bud.width) // 2, 0))

    return trimmed(canvas)


def stones():
    post = gate_post()
    pedestal = honey('sanct-props-r2b', 3, 0.78)

    return {
        'sa-gate-post': {'frames': [post]},
        'sa-gate-post-broken': {'frames': [rows_of(post, post.height - 26, (30, post.height - 10))]},
        'sa-pedestal': {'frames': [pedestal]},
        'sa-pedestal-small': {'frames': [honey('tile-heap-dress-r2', 9, 0.6)]},
        'sa-finial': {'frames': [honey('tile-heap-dress-r2', 7, 0.8)]},
    }


def lit_brazier():
    tripod = painted('lamps', 5, 0.72)
    values = np.asarray(tripod).copy()
    values[:11] = 0
    bowl = trimmed(Image.fromarray(values, 'RGBA'))

    return fire_piece(bowl, [(bowl.width // 2, 1)], big=True)


def lamp_stand():
    lamp = painted('lamps', 3, 0.7)

    return fire_piece(lamp, [(lamp.width - 3, 6)])


def offerings():
    one = {name: {'frames': [painted(source, index, scale)]} for name, source, index, scale in (
        ('sa-spirit-house', 'dress-offerings', 0, 0.62),
        ('sa-banana', 'tile-sanct-dress', 8, 0.8),
        ('sa-lotus-bowl', 'tile-sanct-dress', 10, 0.8),
        ('sa-marigold-pot', 'tile-sanct-dress', 12, 0.8),
        ('sa-garland', 'tile-sanct-dress', 1, 0.8),
        ('sa-marigold-heap', 'tile-sanct-dress', 11, 0.8),
        ('sa-incense', 'tile-sanct-dress', 6, 0.8),
        ('sa-banana-great', 'dress-offerings', 5, 0.5),
        ('sa-marigold-great', 'dress-offerings', 8, 0.55),
        ('sa-lotus-great', 'dress-offerings', 4, 0.5),
    )}

    return {**one, 'sa-candles': candle_group(61, 5, 27), 'sa-candles-b': candle_group(73, 3, 15)}


def sanct_pieces():
    return {
        'sa-gong': gong(0, 0.9, (29, 41), 18),
        'sa-gong-small': gong(1, 0.78, (26, 43), 15),
        'sa-drum': {'frames': [painted('sanct-props-r2b', 2, 0.85)]},
        **stones(),
        'sa-brazier': lit_brazier(),
        'sa-lamp': lamp_stand(),
        **offerings(),
    }
