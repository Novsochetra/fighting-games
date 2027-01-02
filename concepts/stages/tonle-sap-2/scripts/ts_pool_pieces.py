"""The Crash Pool's pieces, cut from their paintings and put through Pixelize.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python ts_pool_pieces.py
"""
import numpy as np
from PIL import Image

from ts_art import MISSION
from ts_calm import calm
from ts_crumbs import without_crumbs
from ts_cut import cut, less_shine, only_hot
from ts_one_sheet import pixelized

OUT = MISSION / 'art/pool'
SHEETS = {'dock': ('dock', 36), 'hull': ('ledge-left', 28), 'small': ('lamp', 32), 'half': ('far-rib', 8), 'hot': ('dock-lamp-left', 8), 'short': ('short-ledge-left', 28)}
# bone in the cold light of a storm; moss and torn edges lose most of their colour
STORM = {'multiply': (0.84, 0.9, 0.94), 'saturation': 0.72, 'lift': 3}
GRADES = {
    # behind the fighters and behind the ledges that he jumps on, so it is the darker one
    'dock': {**STORM, 'multiply': (0.72, 0.81, 0.89), 'saturation': 0.66}, 'hull': {**STORM, 'multiply': (0.83, 0.885, 0.93), 'saturation': 0.64},
    # its mud was painted reddish, which goes purple in cold light
    'small': {'multiply': (0.815, 0.9, 0.905), 'saturation': 0.58, 'lift': 3},
    'short': {**STORM, 'multiply': (0.88, 0.945, 0.985), 'saturation': 0.64},
    'hot': {'multiply': (1.05, 1, 0.9), 'saturation': 1.1},
    'half': {'multiply': (0.72, 0.76, 0.76), 'saturation': 0.62},
}
CUTS = {
    # name: painting, box in it, painted pixels in a game pixel
    'dock': ('dock', (8, 20, 1528, 1004), 4.6),
    'ledge-left': ('ledges', (16, 52, 1488, 484), 8.4),
    'ledge-right': ('ledges', (36, 560, 1492, 992), 8.4),
    'fin': ('ways', (656, 56, 1456, 396), 6.4),
    'buoy': ('ways', (144, 196, 476, 352), 7),
    'hanging-plate': ('ways', (24, 476, 648, 912), 6),
    'boat': ('ways', (696, 656, 1524, 904), 6),
    'way-out': ('way-out', (32, 56, 1096, 1300), 8),
    'lamp': ('things', (20, 28, 312, 474), 5.6),
    'lamp-broken': ('things', (264, 168, 436, 458), 5.6),
    'drill': ('things', (488, 232, 904, 430), 6.4),
    'claw': ('things', (144, 480, 576, 684), 7),
    'heap': ('things', (660, 524, 1472, 666), 7),
    'hoses': ('things', (956, 44, 1200, 494), 6.4),
    'hoses-spark': ('things', (1284, 92, 1484, 360), 6.4),
    'reeds': ('things', (24, 728, 324, 972), 6.4),
    'reeds-low': ('things', (284, 836, 496, 968), 6.4),
    'heron': ('things', (516, 796, 780, 966), 7),
    'frog': ('things', (790, 872, 906, 958), 8),
    'frog-small': ('things', (934, 896, 1022, 958), 8),
    'barrel': ('things', (1092, 748, 1298, 970), 8),
    'lantern': ('things', (1366, 690, 1470, 972), 8),
    'far-rib': ('half-way', (28, 48, 892, 948), 6),
    'far-fin': ('half-way', (884, 168, 1468, 530), 6),
    'far-tree': ('half-way', (464, 524, 860, 948), 6),
    'far-hump': ('half-way', (808, 768, 1500, 948), 6),
    'dock-lamp-left': ('dock', (8, 20, 1528, 1004), 4.6),
    'way-out-lamp': ('way-out', (32, 56, 1096, 1300), 8),
    'lamp-light': ('things', (20, 28, 312, 474), 5.6),
    'spark': ('things', (1284, 92, 1484, 360), 6.4),
    'short-ledge-left': ('short-ledges', (68, 364, 664, 700), 5.7),
    'short-ledge-right': ('short-ledges', (872, 360, 1468, 700), 5.7),
}
# a long level edge was painted almost white from end to end
SHINING = {'dock': (8, 790, 1528, 850), 'ledge-left': (16, 52, 1488, 484), 'ledge-right': (36, 560, 1492, 992),
           'short-ledge-left': (68, 364, 664, 700), 'short-ledge-right': (872, 360, 1468, 700)}
DOCK_FLOOR, FLOOR_LIGHT = (811, 870), 1.25
# painted last, with many loose pixels
CALMED = ('dock', 'short-ledge-left', 'short-ledge-right')
# where in the painting each light is
HOT = {
    'dock-lamp-left': (234, 706, 276, 768),
    'way-out-lamp': (396, 438, 470, 500), 'lamp-light': (200, 90, 300, 130), 'spark': (1410, 260, 1484, 360),
}


def lit_floor(whole):
    """the wall of the dock is toned down behind the fighters; the floor they run on keeps the light of the ground beside it"""
    pixels = np.asarray(whole).copy()
    top, foot = DOCK_FLOOR
    pixels[top:foot, :, :3] = (pixels[top:foot, :, :3] * FLOOR_LIGHT).clip(0, 255).round()

    return Image.fromarray(pixels)


def mend_of(name):
    if name == 'dock':
        return lambda whole: lit_floor(less_shine(whole, SHINING[name]))
    if name in HOT:
        return lambda whole: only_hot(whole, HOT[name])
    if name in SHINING:
        return lambda whole: less_shine(whole, SHINING[name])

    return None


def part(name, grade):
    return cut('pool', *CUTS[name], grade, mend_of(name))


# what stands half way to the far side, as one strip that comes again: name, left edge
HALF_WAY = (('far-rib', 30), ('far-tree', 236), ('far-hump', 312), ('far-fin', 500))
STRIP = 660, 149


def half_way(pieces):
    strip = Image.new('RGBA', STRIP)
    for name, left in HALF_WAY:
        strip.alpha_composite(pieces[name], (left, STRIP[1] - pieces[name].height))

    return strip


if __name__ == '__main__':
    names = list(CUTS)
    starts = [names.index(first) for first, _ in SHEETS.values()] + [len(names)]
    made = []
    for (sheet, (_, colours)), start, end in zip(SHEETS.items(), starts, starts[1:]):
        made += pixelized(f'pool-{sheet}', [part(name, GRADES[sheet]) for name in names[start:end]], colours)

    OUT.mkdir(parents=True, exist_ok=True)
    pieces = {name: picture if name in HOT else without_crumbs(picture) for name, picture in zip(CUTS, made)}
    pieces |= {name: calm(pieces[name]) for name in CALMED}
    for name, picture in {**pieces, 'middle': half_way(pieces)}.items():
        picture.save(OUT / f'{name}.png', optimize=True)
        print(name, picture.size)
