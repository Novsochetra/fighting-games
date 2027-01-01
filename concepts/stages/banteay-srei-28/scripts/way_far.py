"""The Causeway's sky and its far and middle trees: `way-plate.png`, `way-far.png` and `way-back-*.png`, written to `assets/backdrops/banteay-srei-dawn/`, or to the folder given.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python way_far.py [folder]
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

from road_earth import CELL, winding
from sd_art import BACKDROPS, MISSION, backdrop_colour, cleared, graded, pieces, raw_path, trimmed
from sd_one_sheet import pixelized
from way_pieces import no_plum

SCREEN = (448, 216)
SKY_COLOURS = 16
# the gold bands stand over the wood
SKY_CROP = (0, 72, 448, 288)
FAR_COLOURS = 32
FAR_WIDTH = 410
# up to here the painted wood has no temple over it: that part comes a second time, so the temple stands once on a screen
WOOD = 850
# painted columns that lie over each other where the wood runs on into itself
LAP = 160
PINK_REACH = 110
TOWER_AIR = 0.38
TOWER_FOOT = 260
AIR = (214, 206, 184)
MIRRORED = 0.3
DEEP_WATER = {'multiply': (0.62, 0.72, 0.68), 'saturation': 0.7}
WATER_DEPTH = 44
GROUPS = {
    'tall': ((0, 100, 402, 866), 132),
    'fig': ((364, 370, 812, 866), 104),
    'mound': ((772, 542, 1148, 866), 60),
    'palms': ((1144, 230, 1532, 866), 122),
}


def hazed(picture, air, share):
    """what stands far off takes on the colour of the morning air"""
    pixels = np.asarray(picture).astype(float)
    pixels[..., :3] = pixels[..., :3] * (1 - share) + np.array(air) * share
    out = pixels.round().astype(np.uint8)
    out[out[..., 3] == 0] = 0

    return Image.fromarray(out)


def sky():
    whole = Image.open(MISSION / 'chatgpt/way/sky.png').convert('RGBA')
    size = SCREEN[0], round(whole.height * SCREEN[0] / whole.width)

    return pixelized('way-plate', [(whole, size)], SKY_COLOURS)[0].crop(SKY_CROP).convert('RGB')


def free_of_pink(picture):
    """`cleared` takes the towers' plum shade for the backdrop and bites holes in them, so here only the backdrop goes"""
    rgb = np.asarray(picture.convert('RGB')).astype(int)
    clear = np.abs(rgb - backdrop_colour(rgb)).sum(-1) < PINK_REACH
    out = np.dstack([rgb, np.where(clear, 0, 255)]).astype(np.uint8)
    out[clear] = 0

    return no_plum(Image.fromarray(out))


def joined(first, second):
    """two parts of the wood, one running on into the other along the winding line where they are most alike"""
    end, start = first[:, -LAP:], second[:, :LAP]
    cost = np.abs(end[::CELL, ::CELL].astype(float) - start[::CELL, ::CELL]).sum(-1).T + 1
    _, way = min((winding(cost, at) for at in range(4, LAP // CELL - 4)), key=lambda found: found[0])

    lap = start.copy()
    for row, column in enumerate(way):
        lap[row * CELL : (row + 1) * CELL, : column * CELL] = end[row * CELL : (row + 1) * CELL, : column * CELL]

    return np.concatenate([first[:, :-LAP], lap, second[:, LAP:]], 1)


def towers_far(picture):
    """red comes forward: the towers stand behind the wood, so they get more of the morning air than the trees"""
    pixels, pale = np.asarray(picture).copy(), np.asarray(hazed(picture, AIR, TOWER_AIR))
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))
    tower = (red > green + 18) & (np.arange(len(pixels))[:, None] < TOWER_FOOT)
    pixels[tower] = pale[tower]

    return Image.fromarray(pixels)


def far_wood():
    """a strip whose right end goes on into its left end"""
    whole = np.asarray(free_of_pink(Image.open(raw_path('way-far'))))
    long = joined(whole, whole[:, :WOOD])
    ring = joined(long, long[:, : LAP * 2])
    piece = Image.fromarray(ring[:, LAP:-LAP])
    piece = hazed(graded(piece, multiply=(1, 1, 0.97), saturation=0.8), AIR, 0.3)
    piece = towers_far(piece)
    scale = FAR_WIDTH / 1568

    return piece, (round(piece.width * scale), round(piece.height * scale))


def water(wood):
    """the wood upside down, darker and pressed flat: what stands behind the moat lies in it"""
    picture, (width, height) = wood
    foot = picture.crop((0, round(picture.height * MIRRORED), picture.width, picture.height))
    mirror = graded(foot.transpose(Image.Transpose.FLIP_TOP_BOTTOM), **DEEP_WATER)

    return mirror, (width, WATER_DEPTH)


if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else BACKDROPS
    out.mkdir(parents=True, exist_ok=True)
    sky().save(out / 'way-plate.png')

    trees = cleared(Image.open(MISSION / 'chatgpt/way/far-trees.png'))
    wood = far_wood()
    names, parts = ['far', 'water'], [wood, water(wood)]
    for name, (box, height) in GROUPS.items():
        piece = hazed(graded(trimmed(trees.crop(box)), saturation=0.85), AIR, 0.12)
        names.append(f'back-{name}')
        parts.append((piece, (round(piece.width * height / piece.height), height)))

    seen = set()
    for name, picture in zip(names, pixelized('way-far', parts, FAR_COLOURS)):
        # crumbs of the tree beside it on the sheet
        picture = max(pieces(picture), key=lambda piece: piece.width * piece.height)
        picture.save(out / f'way-{name}.png', optimize=True)
        seen |= {colour for _, colour in picture.getcolors(1 << 18) if colour[3]}
        print(name, picture.size)
    print(len(seen), 'colours')
