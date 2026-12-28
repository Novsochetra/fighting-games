"""The dressing of the four eclipse zones (gallery, yard, heart, sanctuary): cuts every piece into
dress/ and the picture decks into decks/, writes their data for the game and lays one labelled
catalogue of them at 3x. It only deletes and rewrites its own names (`ga-`, `ya-`, `he-`, `sa-`,
`ec-`, and the decks it names).

    ~/flux3-env/bin/python bc_ec_dress.py [catalogue.png]
"""
import importlib
import sys

from bc_art import BACKDROPS, save
from bc_ec_catalogue import contact
from bc_ec_common import sized

PARTS = (('bc_ec_gallery', 'gallery_pieces'), ('bc_ec_yard', 'yard_pieces'),
         ('bc_ec_wheel', 'wheel_pieces'), ('bc_ec_heart', 'heart_pieces'),
         ('bc_ec_sanct', 'sanct_pieces'), ('bc_ec_small', 'small_pieces'),
         ('bc_ec_hang', 'hang_pieces'))
OWN = ('ga-*.png', 'ya-*.png', 'he-*.png', 'sa-*.png', 'ec-*.png')


def gathered():
    out = {}
    for module, maker in PARTS:
        try:
            out |= getattr(importlib.import_module(module), maker)()
        except ModuleNotFoundError as missing:
            if missing.name != module:
                raise

    return sized(out)


def decks():
    try:
        return sized(importlib.import_module('bc_ec_decks').deck_pieces())
    except ModuleNotFoundError as missing:
        if missing.name != 'bc_ec_decks':
            raise

    return {}


def saved(pieces, platforms):
    for pattern in OWN:
        for stale in (BACKDROPS / 'dress').glob(pattern):
            stale.unlink()

    for name, look in pieces.items():
        frames = look['frames']
        for i, frame in enumerate(frames):
            save(frame, f'dress/{name}.png' if len(frames) == 1 else f'dress/{name}-{i}.png')

    for name, look in platforms.items():
        save(look['frames'][0], f'decks/{name}.png')


def main():
    pieces, platforms = gathered(), decks()
    saved(pieces, platforms)
    print(len(pieces), 'pieces,', len(platforms), 'decks')
    for name, look in (pieces | platforms).items():
        first = look['frames'][0]
        extra = ' '.join(f'{key}={look[key]}' for key in ('lit', 'walk') if key in look)
        print(f'{name} {first.width}x{first.height} {len(look["frames"])} {extra}')

    try:
        importlib.import_module('bc_ec_data').written(pieces)
    except ModuleNotFoundError as missing:
        if missing.name != 'bc_ec_data':
            raise

    if len(sys.argv) > 1:
        contact(pieces | platforms, sys.argv[1])


if __name__ == '__main__':
    main()
