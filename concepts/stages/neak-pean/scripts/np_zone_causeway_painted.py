"""How the paintings of the Drowned Causeway are cut and set in its light: each from ../chatgpt/ on its own
painted pixels, its plum shade swung round to brown and jade. What a man walks on is the zone's pale honey grey
(`stone`), all walls, piers and arches under it are one old honey brown a good step darker (`masonry`), and what
stands under the water is a little greener and darker."""
from functools import lru_cache

import numpy as np
from PIL import Image

from np_art import MISSION, painting
from np_rides_paint import calmed
from np_zone_edge_kit import unplummed

LIGHT = np.array([0.3, 0.59, 0.11])
# the row of the screen the causeway's water stands at, and the lake's before the weir
LINE, LAKE = 172, 196

HONEY = np.array((1.02, 1.1, 1.02))
GREYED = 0.62
# each painting's own sandstone brought to the wall's
MATCHED = {
    'c-arches': (0.983, 1.006, 1.028), 'c-weir': (0.992, 1.002, 1.015), 'c-kit': (0.979, 1.016, 0.983),
    'c-gate': (0.992, 1, 1.034), 'c-gallery': (1.033, 0.989, 0.949), 'c-boathouse': (0.942, 1.022, 1.108),
    'c-banks': (0.979, 1.008, 1.032), 'c-naga': (0.983, 0.998, 1.086), 'cw-weir': (1.04, 1.085, 1.15),
    'cw-boathouse': (0.94, 1.01, 1.06),
}
# and to the brown of the walls, (multiply, saturation): the lit stones of every painting come to one tone
WALLS = {
    'c-arches': ((0.72, 0.78, 0.73), 0.74), 'c-kit': ((0.72, 0.81, 0.72), 0.8), 'c-banks': ((0.74, 0.8, 0.73), 0.74),
    'c-gate': ((0.77, 0.83, 0.77), 0.74), 'c-naga': ((0.8, 0.85, 0.84), 0.74), 'cw-weir': ((0.83, 0.89, 0.83), 0.78),
    'cw-boathouse': ((0.75, 0.81, 0.74), 0.54), 'cw-wall-b': ((0.96, 0.96, 0.87), 0.86),
    'cw-wall-ends': ((0.79, 0.85, 0.8), 0.92),
}
# honey: the paintings' own warmth, a touch more than one multiply for all gives
WARM = np.array((1.025, 0.99, 0.965))
# the shade in a joint or under a vault is a deep jade brown, never black
SHADE = (42, 47, 38)
# the same stone wet, and drowned; `tide` rows of it darken over the line
WET = (0.62, 0.72, 0.68)
DROWNED = (0.66, 0.82, 0.82)
TIDE = 4


@lru_cache(maxsize=None)
def cut(name, width, colours=40, keyed=True):
    """A painting `width` game pixels across; `rework/<name>` or a name of the folder above."""
    return painting(str(MISSION / 'chatgpt' / f'{name}.png'), width=width, colours=colours, keyed=keyed)


def tinted(picture, multiply=(1, 1, 1), saturation=1.0):
    """One multiply and a little less colour, the plum taken out of the shade; every tone stays apart."""
    pixels = np.asarray(unplummed(picture)).astype(float)
    rgb = pixels[..., :3]
    grey = (rgb @ LIGHT)[..., None]
    pixels[..., :3] = np.clip((grey + (rgb - grey) * saturation) * np.array(multiply), 0, 255)
    pixels[pixels[..., 3] == 0] = 0

    return Image.fromarray(pixels.round().astype(np.uint8))


def stone(name, width, **options):
    """A painting of the road's own sandstone, by its name in rework/."""
    return tinted(cut(f'rework/{name}', width, **options), HONEY * MATCHED.get(name, 1), GREYED)


def masonry(name, width, **options):
    """The same stone in a wall: the painting's own brown, its joints and stains nearly as dark as they are painted."""
    multiply, saturation = WALLS[name]
    pixels = np.asarray(tinted(cut(f'rework/{name}', width, **options), multiply * WARM, saturation)).copy()
    solid = pixels[..., 3] > 0
    pixels[solid, :3] = np.maximum(pixels[solid, :3], SHADE)

    return Image.fromarray(pixels)


def walked(pale, brown, foot):
    """A wall under its walk: the slabs above the row `foot` stay pale."""
    out = brown.copy()
    out.paste(pale.crop((0, 0, pale.width, foot)), (0, 0))

    return out


def calm(picture):
    """The loose grain of a painting put together into clusters."""
    grouped = calmed(np.asarray(picture.convert('RGB')))

    return Image.fromarray(grouped.round().astype(np.uint8)).convert('RGBA')


def drowned(picture, top, line=LINE, deep=DROWNED):
    """The picture's rows from the water's line down green and dim, with a dark tide over it; `top` is
    the screen's row its first one stands on, `deep` what the water does to it."""
    pixels = np.asarray(picture.convert('RGBA')).astype(float)
    row = line - top
    ragged = np.random.default_rng(picture.width).integers(0, 2, picture.width)
    for x in range(picture.width):
        tide = max(0, row - TIDE - int(ragged[x // 3]))
        pixels[tide:max(row, 0), x, :3] *= WET
        pixels[max(row, 0):, x, :3] *= deep

    return Image.fromarray(np.clip(pixels, 0, 255).round().astype(np.uint8))
