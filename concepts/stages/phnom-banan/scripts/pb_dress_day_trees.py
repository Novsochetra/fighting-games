"""The stair's trees and buildings: the ruined laterite gallery one walks through, the great
frangipani, the juice seller's things, the pilgrims' bench, the rockfall and the palisade, and the
raiders' bar gate."""
import numpy as np
from PIL import Image

from pb_dress_day_tools import bit, canvas, graded, keep, noise, small, stand, tiled, trim


def only(picture, *areas):
    """The pixels inside any of `areas` (shares nothing else of the piece)."""
    pixels = np.asarray(picture)
    mask = np.zeros(pixels.shape[:2], bool)
    for left, top, right, bottom in areas:
        mask[top:bottom, left:right] = True
    out = pixels.copy()
    out[~mask] = 0

    return trim(Image.fromarray(out))


def courses(width, height):
    """Laterite courses of the painted stair wall, running on."""
    wall = bit('tile-stair-stairs', 1).crop((45, 7, 165, 49))

    return tiled(wall, width, height)


def broken_top(picture, seed, depth):
    """The top torn away in whole stones: each 14 px of width loses some courses."""
    pixels = np.asarray(picture).copy()
    for x in range(picture.width):
        lost = int(noise((x + seed * 5) // 14, 0, seed) * depth) * 7 + int(noise(x // 3, 1, seed) * 2)
        pixels[:lost, x] = 0

    return Image.fromarray(pixels)


def rim_lit(picture):
    """A warm edge on what faces up after stones are torn away, the light's side."""
    pixels = np.asarray(picture).copy()
    for x in range(picture.width):
        solid = np.nonzero(pixels[:, x, 3])[0]
        if len(solid):
            y = solid[0]
            pixels[y, x, :3] = (214, 146, 84)
            pixels[y + 1:y + 3, x, :3] = (150, 82, 46)

    return Image.fromarray(pixels)


def ruins():
    wall = canvas(84, 46)
    stand(wall, rim_lit(broken_top(courses(84, 42), 11, 4)), 0)
    keep('laterite-wall', wall, 'stair', behind=True, sink=1)


def hill_trees():
    keep('frangipani-bare', small(bit('stair-mid', 1), factor=0.72), 'stair', behind=True, sink=1)
    keep('tall-tree', small(bit('stair-mid', 4), factor=0.82), 'stair', behind=True, sink=1)
    keep('crag-tree', small(bit('stair-mid', 0), factor=0.86), 'stair', behind=True, sink=1)
    keep('boulder-shrine', small(bit('stair-mid', 3), factor=0.8), 'stair', behind=True, sink=1)
    keep('sala', bit('stair-mid', 2), 'stair', behind=True, sink=1)


def pilgrims():
    stall = bit('stair-near', 0)
    keep('juice-stall', only(stall, (0, 0, 37, 60), (37, 0, 45, 26)), 'stair', behind=True, sink=1)
    keep('crate-fence', cut_piece(stall, (41, 26, 70, 50)), 'stair', behind=True, sink=1)
    keep('stall-jar', cut_piece(stall, (68, 34, 83, 50)), 'stair', sink=1)
    row = bit('stair-near', 1)
    keep('vine-boulder', only(row, (50, 38, 90, 77), (64, 31, 86, 38)), 'stair', behind=True, sink=1)
    keep('pilgrim-bench', cut_piece(row, (92, 40, 141, 77)), 'stair', sink=1)
    keep('pilgrim-shrine', cut_piece(row, (141, 26, 160, 77)), 'stair', behind=True, sink=1)
    keep('water-basin', cut_piece(row, (160, 53, 187, 77)), 'stair', behind=True, sink=1)


def cut_piece(picture, area):
    return trim(picture.crop(area))


def torn_side(picture, seed):
    """A painted block's straight right side broken into stones, so that it is no cut edge."""
    pixels = np.asarray(picture).copy()
    for y in range(picture.height):
        reach = 1 - y / picture.height
        lost = int(noise(y // 9, 2, seed) * 9 + noise(y // 3, 3, seed) * 3 + reach * 16)
        pixels[y, picture.width - lost:] = 0

    return Image.fromarray(pixels)


def torn_ends(picture):
    """Both ends of the fallen roof broken off tile by tile."""
    pixels = np.asarray(picture).copy()
    for y in range(picture.height):
        lost = int(noise(y // 5, 4, 9) * 10) + 1
        pixels[y, :lost] = 0
        pixels[y, picture.width - int(noise(y // 5, 5, 9) * 10) - 1:] = 0

    return Image.fromarray(pixels)


def fallen_roof():
    keep('fallen-roof', small(torn_ends(bit('hide-stair-r2', 2)), factor=0.82), 'stair', sink=2)


def barriers():
    keep('rockfall', small(torn_side(bit('rockfall', 0), 5), factor=0.8), 'stair', behind=True,
         sink=1)
    keep('palisade', small(bit('rockfall', 1), factor=0.66), 'stair', behind=True, sink=1)
    gates = [small(graded(bit('gate-break', i), (1.06, 1.0, 0.92)), factor=0.82) for i in (0, 1)]
    keep('bar-gate', gates[0], 'stair', sink=1, lit=[[5, 26]])
    keep('bar-gate-broken', gates[1], 'stair', sink=1)


def build():
    ruins()
    hill_trees()
    pilgrims()
    fallen_roof()
    barriers()
