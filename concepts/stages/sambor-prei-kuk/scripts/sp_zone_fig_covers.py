"""The root-bound brick mass a raider hides behind in the Fig Ruin (`dress/hide-rootmass.png`), from its own
painting (`sp-hide-rootmass`) the way `sp_covers.py` makes every cover, written alone so the other covers
are left as they are.

    python3 sp_zone_fig_covers.py [--look]
"""
import os
import sys

from PIL import Image

import sp_covers as covers
from sp_dress_kit import grounded, piece, save


def rootmass():
    image = piece(covers.NEW['rootmass'], None, covers.ZONE['rootmass'], height=covers.NEW_HEIGHT['rootmass'])

    return grounded(image, covers.ZONE['rootmass'], 'rootmass', thick=1.2)


def main():
    image = rootmass()
    if os.environ.get('LOOK'):
        look = Image.new('RGBA', image.size, (120, 116, 90, 255))
        look.alpha_composite(image)
        look.resize((image.width * 4, image.height * 4), Image.Resampling.NEAREST).save(os.environ['LOOK'])

    if '--look' not in sys.argv:
        save(image, 'hide-rootmass')

    print('hide-rootmass', image.size)


if __name__ == '__main__':
    main()
