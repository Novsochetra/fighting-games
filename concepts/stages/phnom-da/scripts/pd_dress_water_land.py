"""The Drowned Fields' small things: what grows, what was left by who works there."""
import numpy as np
from PIL import Image

from pd_dress_water_finish import despeckled, no_pink, outlined
from pd_dress_water_motion import leaned, same_size, shadowed
from pd_dress_water_paint import fields
from pd_dress_water_tools import cut

EARTH = (22, 28, 20)


def earthed(plant):
    """The clay at a plant's foot came red in the painting: the dike's own brown."""
    pixels = np.asarray(plant).copy()
    red = (pixels[..., 3] > 0) & (pixels[..., 0].astype(int) > pixels[..., 1].astype(int) + 14)
    pixels[red, :3] = (96, 82, 62)

    return Image.fromarray(pixels)


def swaying(plant, reach=2):
    """Three frames of a plant in the wind out of the left: upright, bending, bent."""
    return same_size([leaned(plant, bend) for bend in (0, reach / 2, reach)])


def standing(piece, tint=EARTH):
    return shadowed(outlined(no_pink(piece)), tint)


def field_pieces():
    first, second = 'tile-fields-dress-r2', 'tile-fields-dress-r2b'
    plants = {'rice-a': cut(second, 0, 18), 'rice-b': cut(first, 0, 14), 'grass': cut(second, 4, 19)}
    still = {
        'sheaf': cut(second, 1, 18),
        'straw-heap': cut(second, 6, 21),
        'fish-trap': cut(second, 10, 17),
    }
    out = {name: shadowed(outlined(no_pink(fields(piece)), but=lambda _: _[..., 3] > 0), EARTH) if name in ('sheaf', 'straw-heap')
           else standing(fields(piece)) for name, piece in still.items()}
    out['lotus-tall'] = same_size([leaned(outlined(no_pink(fields(cut(second, 5, 19)))), bend, 0.2) for bend in (0, 1)])
    for name, plant in plants.items():
        out[name] = [shadowed(frame, EARTH, 1) for frame in swaying(despeckled(earthed(no_pink(fields(plant)))))]

    return out
