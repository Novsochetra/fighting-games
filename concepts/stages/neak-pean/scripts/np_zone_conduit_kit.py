"""The Conduit's tile kit, `np-drain`: rework/d-wall in the drain's shade, inside the shapes the kit's own
pictures have. The road wears np_zone_conduit_stone over it, so nothing of it is seen but its lip.
"""
import numpy as np
from PIL import Image

from np_art import BACKDROPS
from np_zone_conduit_cells import art
from np_zone_conduit_tone import toned

# the kit's fills, sides, inner corners and undersides (np_kit_shade_atlas.py): on this road they would only stick out
# of the painted vault as grey stubs, so they are clear, and its own dark-edged courses are its end
HIDDEN = {'fill-np-drain': [slice(None)], 'kit-np-drain': [slice(32, 80)],
          'top-np-drain': [slice(32, 48), slice(80, 96)]}
SHEETS = {'fill-np-drain': 0.16, 'kit-np-drain': 0.16, 'top-np-drain': 0.16, 'np-drain-back': 0.04}
WIDE = 384


def worn(name, light):
    """The picture's own shape, filled with the painted wall."""
    shape = np.asarray(Image.open(BACKDROPS / f'{name}.png').convert('RGBA'))[..., 3].copy()
    for rows in HIDDEN.get(name, []):
        shape[rows] = 0

    wall = toned(art('d-wall', WIDE, keyed=False), light)
    tall, wide = shape.shape
    out = np.tile(wall, (tall // wall.shape[0] + 1, wide // wall.shape[1] + 1, 1))[:tall, :wide].copy()
    out[..., 3] = shape
    out[shape == 0] = 0

    return Image.fromarray(out)


def build():
    return {name: worn(name, light) for name, light in SHEETS.items()}
