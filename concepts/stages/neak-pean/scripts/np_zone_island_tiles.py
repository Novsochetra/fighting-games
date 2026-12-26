"""The Island's plain road tiles, `*-np-isle.png`. The painted stone lies whole over them
(np_zone_island_stone.py), so only a pixel or two shows, where a painted corner is chipped: there it is the
shade of old masonry (`chatgpt/rework/c-wall`). The sheets keep their shapes; what fills them is the painting.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_island_tiles.py
"""
import numpy as np
from PIL import Image

from np_art import BACKDROPS, graded, save
from np_zone_island_kit import picture_of, reworked, unplummed, values_of

SHEETS = ('kit', 'mat', 'fill')
SHADE = (0.42, 0.36, 0.32)


def build():
    wall = values_of(graded(unplummed(reworked('c-wall', 256, 28, False)), SHADE))
    for name in SHEETS:
        shape = values_of(Image.open(BACKDROPS / f'{name}-np-isle.png'))
        rows, columns = np.indices(shape.shape[:2])
        shape[..., :3] = wall[rows % wall.shape[0], columns % wall.shape[1], :3]
        save(picture_of(shape), f'{name}-np-isle.png')


if __name__ == '__main__':
    build()
