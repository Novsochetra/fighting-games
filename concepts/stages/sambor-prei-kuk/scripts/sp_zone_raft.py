"""The Old Moat's own scenery, nearer than the far bank and further than the rafts: the outer embankment
the ferry leaves, a heap of fallen blocks, and the arches of the older crossing that run on to the far
landing, each with its grass, creepers, lamps and birds.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_raft.py [name ...]
"""
import sys

import numpy as np
from PIL import Image
from scipy import ndimage

from sp_art import GAME, onto, save, shrunk
from sp_layers_west_kit import FOLDER, finished, hazed, image, rgba, toned
from sp_zone_raft_arch import arched
from sp_zone_raft_ends import ended, tufted, weir
from sp_zone_raft_lamp import lamp_niche
from sp_zone_raft_lip import grown_over
from sp_zone_raft_mass import mass, topped
from sp_zone_raft_near import boughs, shore
from sp_zone_raft_outline import CHOKED, LANDING, LEAD, LOOSE, OPEN, WATER, WIDTH, outlines
from sp_zone_raft_plants import arum, bent_reeds, sedge
from sp_zone_raft_rubble import choked, strewn
from sp_zone_raft_stones import lit_stones, stood_back
from sp_zone_raft_tones import standing_tones

DRESS = GAME / 'backdrops/sambor-prei-kuk/dress'


def dress(name, height=None):
    picture = Image.open(DRESS / f'{name}.png').convert('RGBA')

    return shrunk(picture, height=height) if height else picture


def standing(picture, items):
    # (name, x of its middle, foot row, height to shrink it to, or None)
    for name, x, foot, height in items:
        piece = dress(name, height)
        picture.alpha_composite(piece, (x + LEAD - piece.width // 2, foot + 1 - piece.height))

    return picture


# grass, ferns, a sapling and old trees grow on the wall's top, and a broken gopura stands on
# the crossing; past it nothing rises, as the round tower is seen over it from the far landing
PLANTS = [
    ('tree-round', -40, 106, 82), ('fo-cycad', 70, 106, None), ('fo-fern', 20, 106, None),
    ('mo-grass', 120, 141, None), ('fo-grass-tall', 140, 141, None),
    ('mo-reeds', 224, WATER, None), ('fi-sapling-heap', 360, 139, 30),
    ('tower-lone', 572, 139, 66), ('fo-grass', 620, 153, None), ('fo-fern', 646, 129, None), ('fo-grass-low', 688, 147, None),
    ('fi-seedling', 838, 141, None), ('mo-grass', 872, 125, None),
    ('tree-round', 914, 111, 54), ('fo-grass-tall', 944, 111, None), ('mo-reeds', 1034, WATER, None),
]
# drawn for their place (sp_zone_raft_plants.py), no two alike: (picture, x, foot row)
GROWN = [
    (bent_reeds(26, -9, 3), 50, WATER), (arum(20, 4), 190, WATER - 2), (bent_reeds(34, 11, 7, 9), 318, WATER),
    (sedge(15, 2), 388, WATER - 8), (arum(24, 9, 7), 500, WATER), (sedge(13, 5), 616, WATER - 20), (bent_reeds(28, 8, 12, 12), 716, WATER),
    (arum(17, 12, 5), 760, WATER - 12), (sedge(16, 8), 842, WATER - 1), (bent_reeds(31, -12, 16, 10), 992, WATER - 4), (sedge(12, 6), 1012, WATER - 7),
    # one crosses the edge of each culvert
    (bent_reeds(19, 7, 23, 7), 94, WATER), (arum(13, 31, 4), 588, WATER), (bent_reeds(17, -6, 27, 6), 694, WATER),
]
# creepers and roots over the lips, some just where a wall has broken off
HUNG = [
    ('hang-creep-24', 58, 104),
    ('hang-root-24', 582, 138), ('hang-creep-24', 645, 128), ('hang-root-32', 842, 140), ('hang-creep-24', 796, 140),
    ('hang-root-24', 892, 112), ('hang-creep-32', 926, 112), ('hang-root-32', 943, 110),
]

# grass over the lowest corners of what has broken off: (x, foot row); and the first stake of the old fish weir
CORNERS = [(525, WATER - 6), (663, 145), (706, WATER - 9), (604, 154), (376, 159)]
WEIR = 408
# from where to where the ruins go back into the light, behind the far landing
FAR_LANDING = 700 + LEAD, 880 + LEAD


def ruins():
    whole, solid, voids = outlines()
    stone = solid & ~voids
    picture = lit_stones(mass(solid, voids, seed=3), stone)
    picture, stone = ended(picture, whole, solid, voids, WATER)
    solid = stone | (solid & voids)
    picture = tufted(topped(picture, stone, seed=5), CORNERS, LEAD)
    picture = arched(picture, voids & solid, (LANDING, *OPEN), WATER, LEAD)
    picture = choked(lamp_niche(picture, voids & solid), voids & solid, CHOKED, WATER, LEAD)
    standing(picture, PLANTS)
    for name, x, row in HUNG:
        piece = dress(name)
        picture.alpha_composite(piece, (x + LEAD - piece.width // 2, row))

    picture = grown_over(picture, LEAD)
    strewn(picture, LOOSE, WATER, LEAD)
    for plant, x, foot in GROWN:
        picture.alpha_composite(plant, (x + LEAD - plant.width // 2, foot + 1 - plant.height))

    picture = weir(mirrored(picture, solid), WEIR + LEAD, WATER)
    picture = stood_back(picture, *FAR_LANDING)

    return hazed(toned(picture, 0.92, 1.22), (192, 214, 222), 0.07, foot=0.03)


def mirrored(picture, solid):
    # the water under the ruins gives them back, dark and broken into level dashes
    values = rgba(picture)
    columns = np.arange(WIDTH)
    for down in range(1, 7):
        row = values[WATER - down * 2]
        seen = (row[:, 3] > 0) & (np.sin(columns * 0.21 + down * 2.3) + np.sin(columns * 0.07) > -0.6 + down * 0.2)
        # a thin stalk gives back a lone dark pixel, and a row of those is a dotted line
        seen = ndimage.binary_opening(seen, np.ones(3))
        shift = (-1, 1)[down % 2]
        dark = np.roll(row[:, :3], shift, axis=0) * 0.5 + np.array((34.0, 72.0, 80.0)) * 0.5
        target = values[WATER + down]
        target[:, :3] = np.where(seen[:, None], dark, target[:, :3])
        target[:, 3] = np.where(seen, 255, target[:, 3])

    values[WATER + 7:] = 0

    return image(values)


LAYERS = {'raft-ruins': ruins, 'raft-boughs': boughs, 'raft-shore': shore}
# rows of clear sky left out of a low picture (`offsetY` in the scene)
TOPS = {'raft-shore': 150}


def solidified(picture):
    # a pixel is there or not: what half covers is kept whole
    values = rgba(picture)
    values[..., 3] = np.where(values[..., 3] >= 128, 255, 0)
    values[values[..., 3] == 0] = 0

    return image(values)


def laid(name):
    picture = solidified(LAYERS[name]())
    if name != 'raft-ruins':
        return finished(picture, name, top=TOPS.get(name, 0))

    done = onto(picture, standing_tones(name))
    save(done, f'{FOLDER}/{name}.png')

    return done


if __name__ == '__main__':
    for asked in sys.argv[1:] or LAYERS:
        print(asked, laid(asked).size)
