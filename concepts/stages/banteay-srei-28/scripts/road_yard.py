"""The hamlet's yard, off three sheets, each with one small set of colours: its timber (the farm house and small
things), its plants, which lose their green when they share with the timber, and its hens and egret.

    dress/yard-*.png, fx/yard-*.png

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python road_yard.py
"""
import numpy as np
from PIL import Image

from sd_art import CACHE, MISSION, cleared, graded, labelled, pieces, save, sheet, trimmed
from sd_one_sheet import pixelized

SOURCE = MISSION / 'chatgpt/road'
TIMBER_COLOURS = 24
PLANT_COLOURS = 18
LIFE_COLOURS = 14

# the paintings are lit warmer than the road's night; toned before Pixelize picks the colours
TIMBER_TONE = {'multiply': (0.9, 0.86, 0.84), 'saturation': 1.0}
# a leaf turns greener, a palm's trunk and its dry leaves greyer
LEAF = (0.7, 0.88, 0.78)
TRUNK = (0.8, 0.82, 0.84)
# what stands before the hero is dark, so the eye goes past it
FRONT_TONE = {'multiply': (0.42, 0.52, 0.56), 'saturation': 0.8}
IN_FRONT = {'taro', 'reeds'}
# the morning comes from the left: the right end of what is wide stands further in the shade
SHADE = (0.72, 0.76, 0.86)

# the lamp burns: its glass is painted sooty and pale
LAMP_TONE = {'multiply': (1.35, 0.98, 0.5), 'saturation': 1.0}
# its wire hangs on past the hook on the right, so it is cut off there
LAMP_WIDE = 54

# game pixels for each painted one
HOUSE = 0.21
PALM = 0.185
NEAR = 0.13
GRASS = 0.18
FRONT = 0.27

# the painting's things, left to right, row by row, and how large each is in the game
THINGS = [
    ('banana', 0.19), ('jars', NEAR), ('straw', 0.14), ('basket', NEAR), ('lamp', 0.13), ('tuft-0', GRASS),
    ('tuft-1', GRASS), ('tuft-2', GRASS), ('tuft-3', GRASS), ('taro', FRONT), ('reeds', FRONT),
]
TIMBER = {'house', 'jars', 'basket', 'lamp'}
# at this size the straw is loose dots and no shape
LEFT_OUT = {'straw'}
# these stand on layers of their own, laid by road_trees_near.py and road_front.py
ON_LAYERS = {'palm-pair', 'palm-low', 'banana', 'taro', 'reeds'}
# painted and kept on the sheet, as its colours count there, but the road sets it nowhere
SPARE = {'tuft-1'}

# each pose's left edge in the painting, set so the animal's standing foot stays on one spot
HEN = {'boxes': [30, 274, 504, 751, 1030, 1282], 'rows': (50, 272), 'wide': 236, 'scale': 0.085}
CHICK = {'boxes': [350, 582, 800, 1068], 'rows': (344, 460), 'wide': 130, 'scale': 0.085}
EGRET = {'boxes': [40, 307, 583, 855, 1190], 'rows': (520, 946), 'wide': 292, 'scale': 0.078}


def sized(picture, scale):
    return picture, (max(1, round(picture.width * scale)), max(1, round(picture.height * scale)))


# a leg is under a pixel wide, and is lost where it falls between two: each pose is tried this many painted pixels to
# the side, and the one that comes out whole is kept
NUDGES = [(across, down) for across in range(0, 12, 2) for down in (0, 5)]


def tries(picture, animal):
    top, bottom = animal['rows']
    wide = animal['wide']

    return [
        [sized(picture.crop((left - x, top + y, left - x + wide, bottom + y)), animal['scale']) for x, y in NUDGES]
        for left in animal['boxes']
    ]


def broken(frame):
    solid = np.asarray(frame)[..., 3] > 0

    return labelled(solid)[1], -solid.sum()


def painted():
    house, *palms = pieces(cleared(Image.open(SOURCE / 'house.png')), smallest=4000)
    things = pieces(cleared(Image.open(SOURCE / 'things.png')), gap=8, smallest=600, rows=True)
    assert len(palms) == 2 and len(things) == len(THINGS), (len(palms), len(things))

    parts = {'house': sized(house, HOUSE), 'palm-pair': sized(palms[0], PALM), 'palm-low': sized(palms[1], PALM)}
    named = {name: (thing, scale) for thing, (name, scale) in zip(things, THINGS) if name not in LEFT_OUT}
    lamp, scale = named['lamp']
    named['lamp'] = graded(lamp.crop((0, 0, LAMP_WIDE, lamp.height)), **LAMP_TONE), scale
    parts |= {name: sized(*thing) for name, thing in named.items()}

    return parts


def shaded(picture):
    pixels = np.asarray(picture).astype(float)
    across = np.linspace(0, 1, picture.width)[None, :, None] ** 1.4
    pixels[..., :3] *= 1 + (np.array(SHADE) - 1) * across

    return Image.fromarray(pixels.round().astype(np.uint8))


def timbered(_, picture):
    return shaded(graded(picture, **TIMBER_TONE))


def planted(name, picture):
    if name in IN_FRONT:
        return graded(picture, **FRONT_TONE)

    pixels = np.asarray(picture).astype(float)
    red, green = pixels[..., 0], pixels[..., 1]
    leafy = np.clip((green / np.maximum(red, 1) - 0.74) / 0.08, 0, 1)[..., None] if 'palm' in name else 1
    pixels[..., :3] *= np.array(TRUNK) + (np.array(LEAF) - TRUNK) * leafy

    return shaded(Image.fromarray(pixels.round().astype(np.uint8)))


def set_of(name, parts, colours, tone):
    done = pixelized(name, [(tone(piece, picture), size) for piece, (picture, size) in parts.items()], colours)
    pictures = [trimmed(picture) for picture in done]
    for piece, picture in zip(parts, pictures):
        save(picture, CACHE / f'done-{piece}.png' if piece in ON_LAYERS | SPARE else f'dress/yard-{piece}.png')

    return pictures


def life():
    picture = cleared(Image.open(SOURCE / 'animals.png'))
    animals = [('hen', HEN), ('chick', CHICK), ('egret', EGRET)]
    named = [(f'{name}-{i}', tried) for name, animal in animals for i, tried in enumerate(tries(picture, animal))]
    done = iter(pixelized('road-life', [part for _, tried in named for part in tried], LIFE_COLOURS))

    kept = []
    for name, tried in named:
        frame = min((next(done) for _ in tried), key=broken)
        print(name, 'in', broken(frame)[0], 'piece(s)')
        save(frame, f'fx/yard-{name}.png')
        kept.append(frame)

    return kept


if __name__ == '__main__':
    parts = painted()
    timber = {name: part for name, part in parts.items() if name in TIMBER}
    plants = {name: part for name, part in parts.items() if name not in TIMBER}
    dress = set_of('road-timber', timber, TIMBER_COLOURS, timbered)
    dress += set_of('road-plants', plants, PLANT_COLOURS, planted)
    print(sheet(dress, CACHE / 'look-yard.png', scale=3, across=7))
    print(sheet(life(), CACHE / 'look-life.png', scale=8, across=8))
