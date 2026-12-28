"""The Carved Gallery's own pictures, all of them: its pieces (`dress/zg-*`, `dress/hide-heap`), its two
decks, the wall with its openings and the court with the yard below it.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python bc_zone_gallery.py [catalogue.png]
"""
import sys

from bc_art import BACKDROPS, save
from bc_ec_catalogue import contact
from bc_ec_common import sized
from bc_zone_gallery_court import court
from bc_zone_gallery_decks import deck_pieces
from bc_zone_gallery_lights import light_pieces
from bc_zone_gallery_mason import mason_pieces
from bc_zone_gallery_roots import root_pieces
from bc_zone_gallery_stones import stone_pieces
from bc_zone_gallery_wall import carved
from bc_zone_gallery_works import work_pieces


def main():
    pieces = sized({**stone_pieces(), **work_pieces(), **mason_pieces(), **root_pieces(),
                    **light_pieces()})
    decks = sized(deck_pieces())
    for stale in (BACKDROPS / 'dress').glob('zg-*.png'):
        stale.unlink()

    for name, look in pieces.items():
        frames = look['frames']
        for i, frame in enumerate(frames):
            save(frame, f'dress/{name}.png' if len(frames) == 1 else f'dress/{name}-{i}.png')

        print(name, frames[0].size, len(frames), look.get('lit', ''))

    for name, look in decks.items():
        save(look['frames'][0], f'decks/{name}.png')
        print(name, look['frames'][0].size, look['walk'])

    save(carved(), 'gallery-carved.png')
    save(court(), 'gallery-yard.png')
    if len(sys.argv) > 1:
        contact(pieces | decks, sys.argv[1])


if __name__ == '__main__':
    main()
