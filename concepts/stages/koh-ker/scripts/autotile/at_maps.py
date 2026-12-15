"""Test maps for the autotile kits, laid at game scale over the zone's own backdrop and grade:

    python3 at_maps.py [material ...]   writes autotile-notes/map-<material>.png (1x) and -x3.png

Each picture is two screens. The upper is laid cell by cell (`at_tiler.py`): a stepped hill, floating
ledges, a cave with all four inner corners, one-course platforms and a pillar. The lower is laid
column by column in 8 px steps (`at_steps.py`): 8, 16 and 24 px risers, an 8 px stair up and down,
a 16 px stair, a pit and free 8 px treads.
"""
import sys

import numpy as np
from PIL import Image

from at_kits import OUT
from at_source import NOTES
from at_steps import stepped
from at_tiler import laid

BACKDROPS = OUT.parent
MAP = [
    '................................................',
    '................................................',
    '...............................#................',
    '..........######...............#........####....',
    '...............................#................',
    '..................................###...........',
    '.......###...........############...............',
    '......#####.....###..##BBBBBBBB##.......#.......',
    '.....#######.........##BBBBBBBB####.....#.......',
    '...#########.....#...#BBBBBBBBBBB##.....#....###',
    '..##########.....#...#BB###BBBBBBB#...#########.',
    '############.....##..##############.############',
    '##################################.#############',
]
# the lower screen's column tops (px from the picture's top), and its treads (column, top, width)
STEPS = [
    *[176] * 3, 168, 168, 152, 152, 128, 128, 128, 136, 144, 152, 160, 168, 176, 176,
    *[160, 144, 128, 112], 112, 112, 120, 120, 200, 200, 120, 120, 128, 136, 144, 152,
    *[152, 144, 136, 128, 120, 112, 112, 104, 104, 96, 96, 96, 96, 96, 96],
]
TREADS = [(4, 120, 3), (12, 96, 1), (33, 64, 4)]
# each kit's depth shade, the theme's kitShades (art/painted-themes/koh-ker.js)
SHADES = {
    'earth': (60, 36, 28), 'laterite': (122, 48, 36),
    'sandstone': (52, 72, 74), 'upper': (44, 74, 92), 'summit': (44, 74, 92),
}
# material: (plate, far layers, grade wash and strength), as koh-ker-scenes.js and the theme
ZONES = {
    'earth': ('back-road', ['road-far', 'road-mid'], ((228, 240, 196), 0.1)),
    'laterite': ('back-moat', ['moat-pyramid', 'moat-mid'], ((255, 244, 220), 0.06)),
    'sandstone': ('back-tiers', ['tiers-far', 'tiers-wall'], ((255, 240, 204), 0.08)),
    'upper': ('back-storm', ['upper-far'], ((200, 220, 230), 0.22)),
    'summit': ('back-storm', ['summit-canopy'], ((180, 204, 216), 0.28)),
}


def backdrop(material, size):
    plate, layers, _ = ZONES[material]
    width, height = size
    out = Image.new('RGBA', size)
    back = Image.open(BACKDROPS / f'{plate}.png').convert('RGBA')
    for x in range(0, width, back.width):
        out.paste(back, (x, 0))
    for name in layers:
        layer = Image.open(BACKDROPS / f'{name}.png').convert('RGBA')
        for x in range(0, width, layer.width):
            out.alpha_composite(layer, (x, height - layer.height))

    return np.asarray(out, dtype=np.float64)


def graded(values, material):
    wash, strength = ZONES[material][2]
    values[..., :3] *= (1 - strength) + strength * np.array(wash) / 255

    return values


def screen(material, ground):
    picture = backdrop(material, (ground.shape[1], 216))
    top = 216 - ground.shape[0]
    alpha = ground[..., 3:4].astype(np.float64) / 255
    picture[top:, :, :3] = ground[..., :3] * alpha + picture[top:, :, :3] * (1 - alpha)

    return graded(picture, material)


def test_map(material):
    path = OUT / f'kit-auto-{material}.png'
    cells = screen(material, laid(MAP, path, SHADES[material]))
    steps = screen(material, stepped(STEPS, path, SHADES[material], 216, TREADS))
    both = np.clip(np.rint(np.concatenate([cells, steps], axis=0)), 0, 255).astype(np.uint8)
    image = Image.fromarray(both, 'RGBA')
    image.save(NOTES / f'map-{material}.png')
    image.resize((image.width * 3, image.height * 3), Image.NEAREST).save(NOTES / f'map-{material}-x3.png')


if __name__ == '__main__':
    for name in sys.argv[1:] or ['earth', 'laterite', 'sandstone', 'upper', 'summit']:
        test_map(name)
        print('map', name)
