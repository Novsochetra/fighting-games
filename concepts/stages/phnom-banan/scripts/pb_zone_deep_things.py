"""What stands in the Deep: the diggers' rails, cart and pit prop, and the covers in the cave's own colours.

    python pb_zone_deep_things.py          # writes dress/dp-mine-*, hide-deep-*
"""
import numpy as np
from PIL import Image

from pb_art import BACKDROPS, save
from pb_zone_deep_lay import blank, lay
from pb_zone_deep_tones import luminance, pictured
from pb_zone_deep_wood import IRON, STEPS, WOOD, part


def rails(width):
    """The track as it lies in the cave's floor: the rail over its sleepers, the ballast left to the rock."""
    track, out = part(12, 41, 138, 54), blank(width, 13)
    lay(out, track, 0, 0)
    # the rail itself is iron, its sleepers are wood
    out[:7, :, :3] = IRON[np.digitize(luminance(out[:7]), STEPS)]

    return out


def recoloured_cover(name):
    """A cover of the caves in this cave's tones: wood aged, sacks of weathered straw, iron cold."""
    values = np.asarray(Image.open(BACKDROPS / f'dress/hide-{name}.png').convert('RGBA')).copy()
    red, blue = values[..., 0].astype(int), values[..., 2].astype(int)
    step = np.digitize(luminance(values), STEPS)
    values[..., :3] = np.where((red > blue + 14)[..., None], WOOD[step], IRON[step])
    values[values[..., 3] < 128] = 0

    return values


def main():
    save(pictured(rails(108)), 'dress/dp-mine-rail.png')
    save(pictured(part(224, 12, 288, 59)), 'dress/dp-mine-cart.png')
    save(pictured(part(104, 77, 174, 134)), 'dress/dp-mine-prop.png')
    for name in ('sacks', 'tub-sledge'):
        save(pictured(recoloured_cover(name)), f'dress/hide-deep-{name}.png')


if __name__ == '__main__':
    main()
