"""Puts a zone's finished pictures where the game reads them, not a pixel of them changed: its tile set from Pixelize,
and its pieces from `art/<zone>/`, each only where its zone file asks for it.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pk_to_game.py trail
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps

from pk_art import BACKDROPS, GAME, MISSION
from pk_corner import low_corners
from pk_design import zone_of

SETS = Path.home() / '.pixelize/8791/tiles'
SCREEN_WIDE, SCREEN_TALL = 384, 216
ZONES = {
    'trail': 'zone-1-trail', 'river': 'zone-2-river', 'cave': 'zone-3-cave', 'falls': 'zone-4-falls',
    'elephant': 'zone-5-elephant', 'crown': 'zone-6-crown',
}
# what moves, is lit or lies over the heroes is a picture of the zone's air, not of its ground or its scene
IN_THE_AIR = {
    'trail': ['macaque-eats', 'macaque-looks', 'macaque-hangs', 'hornbill', 'hornbill-up', 'hornbill-down', 'lizard'],
    'river': ['fall-1', 'fall-2', 'splash-1', 'splash-2', 'lilies', 'lilies turned', 'heron', 'heron-fishes', 'kingfisher',
              'kingfisher-flies', 'turtle', 'otter', 'otter-swims', 'dragonfly', 'dragonfly-blue'],
    'cave': ['bat-down', 'bat-up', 'bat-hangs', 'blind-fish', 'frog'],
    'falls': ['eagle', 'swallow', 'swallow-up', 'swallow-down', 'squirrel'],
    'elephant': ['deer', 'deer-eats', 'peahen', 'butterfly', 'butterfly-shut', 'dog-sleeps', 'blossoms'],
    'crown': [],
}
# and what breaks is the road's own sheet of goods
GOODS = {'basket', 'jar', 'crate'}


def saved(picture, place):
    """With a palette where it has few enough colours: the same pixels in a smaller file"""
    pixels = np.asarray(picture.convert('RGBA')).copy()
    pixels[pixels[..., 3] == 0] = 0
    colours, spots = np.unique(pixels.reshape(-1, 4), axis=0, return_inverse=True)
    out = Image.fromarray(pixels)
    clear = {}
    if len(colours) <= 256:
        out = Image.fromarray(spots.reshape(pixels.shape[:2]).astype(np.uint8), 'P')
        out.putpalette(colours[:, :3].astype(np.uint8).tobytes())
        clear = {'transparency': bytes(colours[:, 3].astype(np.uint8))}

    place.parent.mkdir(parents=True, exist_ok=True)
    out.save(place, optimize=True, **clear)
    assert (np.asarray(Image.open(place).convert('RGBA')) == pixels).all(), place


def picture_of(zone, name):
    bare, _, turned = name.partition(' ')
    picture = Image.open(MISSION / f'art/{zone}/{bare}.png').convert('RGBA')

    return ImageOps.mirror(picture) if turned else picture


# of a 16 pixel tile: the two corners on an underside, whose stones end in a straight line within the roof over them
UNDERSIDES = 64, 128


def corners_of(picture):
    unit = picture.height // 32
    out = low_corners(picture)
    out.paste((0, 0, 0, 0), (UNDERSIDES[0] * unit, 0, UNDERSIDES[1] * unit, picture.height))

    return out


def tiles_to_game(number):
    folder = SETS / str(number)
    facts = json.loads((folder / 'set.json').read_text())
    for part in facts['made']:
        picture = Image.open(folder / f'{part}.png').convert('RGBA')
        saved(corners_of(picture) if part == 'corner' else picture, BACKDROPS / f"{part}-{facts['name']}.png")


def seen(zone, speed, x):
    """a piece far off may stand so far along that the zone ends before it comes into view"""
    return x < SCREEN_WIDE + speed * (zone.wide - SCREEN_WIDE)


def zone_to_game(name):
    zone = zone_of(ZONES[name])
    tiles_to_game(zone.tile_set)
    far = picture_of(name, zone.far)
    saved(far.crop((0, zone.far_from, far.width, zone.far_from + SCREEN_TALL)), BACKDROPS / f'pk2-{name}-far.png')

    air = IN_THE_AIR[name]
    behind = {piece for speed, pieces in zone.behind for piece, x, _ in pieces if seen(zone, speed, x)}
    dress = {piece for piece, *_ in zone.on_top if piece not in GOODS}
    for folder, pieces in {'': behind - {*air}, 'dress/': dress - {*air}, 'fx/': air}.items():
        for piece in sorted(pieces):
            saved(picture_of(name, piece), BACKDROPS / f"{folder}pk2-{name}-{piece.replace(' ', '-')}.png")


# the picture of each gate: the file it is the way out in, and whether its doorway is on the left as it is painted
GATES = {'start': ('phnom-kulen-in', False), 'end': ('phnom-kulen', True)}


def gates_to_game():
    doors = GAME / 'sprites/props/doors'
    for picture, (file, closes) in GATES.items():
        painted = picture_of('gates', picture)
        turned = ImageOps.mirror(painted)
        saved(painted if closes else turned, doors / f'{file}.png')
        saved(turned if closes else painted, doors / f'{file}-out.png')

    saved(picture_of('gates', 'breakables'), GAME / 'sprites/lake/pk2-breakables.png')


if __name__ == '__main__':
    gates_to_game()
    for zone in sys.argv[1:] or ZONES:
        zone_to_game(zone)
