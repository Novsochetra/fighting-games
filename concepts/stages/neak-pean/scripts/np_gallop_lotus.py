"""The lotus field the raft goes through: the plant of chatgpt/lotus-sway.png in its
four poses, and the pads of the painting `np-water-plants`, two sheet px to a world px. A group is a
few whole plants beside each other, each at another moment of its sway and deeper in the lake than
the next, so their feet are always under it."""
import numpy as np
from PIL import Image

from np_art import BACKDROPS, graded, pieces, raw_path
from np_gallop_own import REWORK, aired, own_pixels
from np_planes import firmed_up

DRESS = BACKDROPS / 'dress'
SWAY, PLANTS = (REWORK.parent / 'lotus-sway.png', 8.04), (raw_path('water-plants'), 8)
LIGHT = {'multiply': (0.86, 0.84, 0.78), 'saturation': 0.56}
AIR = 0.2
ORDER = (0, 1, 2, 3, 2, 1)
# each plant of a group: how far along, how much deeper than the first, its moment, and if mirrored
GROUPS = {
    'lotus-a': (112, [(2, 14, 0, False), (52, 0, 2, True), (30, 22, 4, False)]),
    'lotus-b': (94, [(34, 6, 3, False), (0, 20, 1, True)]),
}
HIGH = 76
# the outline of the field's plants as firmed_up() leaves it, a red black, and the jade of the lily pads'
JADE_LINES = {(56, 50, 50): (44, 57, 55), (48, 46, 44): (41, 51, 50), (75, 71, 63): (56, 72, 66)}
# what lies on the lake or stands low over it: each painted thing's place along, and its foot's height
# over the picture's last row
THINGS = ('pads', 'flower', 'bud', 'seeds', 'bloom', 'clump')
ON_THE_LAKE = {
    'lotus-low': (78, 46, [('seeds', 34, 20), ('flower', 8, 10), ('bud', 58, 12), ('clump', 0, 0), ('pads', 34, 1)]),
}


def light(picture):
    return firmed_up(aired(graded(picture, **LIGHT), AIR))


def jade_lined(picture):
    pixels = np.asarray(picture.convert('RGBA')).copy()
    for red, jade in JADE_LINES.items():
        pixels[(pixels[..., :3] == red).all(-1) & (pixels[..., 3] > 0), :3] = jade

    return Image.fromarray(pixels)


def group(poses, wide, plants, moment):
    out = Image.new('RGBA', (wide, HIGH))
    for along, deep, later, mirrored in plants:
        plant = poses[ORDER[(moment + later) % len(ORDER)]]
        turned = plant.transpose(Image.FLIP_LEFT_RIGHT) if mirrored else plant
        # what of it is under the group's last row is under the lake as well
        out.alpha_composite(turned.crop((0, 0, turned.width, HIGH - deep)), (along, HIGH - turned.height + deep))

    return out


def on_the_lake(found, size, things):
    out = Image.new('RGBA', size)
    for name, along, up in things:
        thing = found[THINGS.index(name)]
        out.alpha_composite(thing, (along, size[1] - up - thing.height))

    return out


def main():
    poses = pieces(jade_lined(light(own_pixels(*SWAY))), smallest=200)
    for name, (wide, plants) in GROUPS.items():
        for moment in range(len(ORDER)):
            group(poses, wide, plants, moment).save(DRESS / f'pale-{name}-{moment}.png', optimize=True)

    found = pieces(light(own_pixels(*PLANTS)), smallest=40, rows=True)
    for name, (wide, high, things) in ON_THE_LAKE.items():
        on_the_lake(found, (wide, high), things).save(DRESS / f'pale-{name}.png', optimize=True)


if __name__ == '__main__':
    main()
