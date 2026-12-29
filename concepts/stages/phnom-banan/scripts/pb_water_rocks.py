"""Rocks that stand in the water, cut out of one painting (chatgpt/water-rocks): three groups for the dark river of
the Deep, and the islet with its reeds under the bridge's first span. The user's Pixelize makes the pixels, one set
of colours for the cave's and one for the river's.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pb_water_rocks.py
"""
from PIL import Image

from pb_art import MISSION, cleared, save
from pb_one_sheet import pixelized
from pb_painted_parts import boxes, quieter

# as they lie in the painting: the name and how wide in the game
CAVE = [('dp-rocks-long', 132), ('dp-rocks-round', 96), ('dp-rocks-slab', 80)]
RIVER = [('br-islet', 152)]
SHEETS = (('cave-rocks', CAVE, 14, (0.1, 0.82)), ('river-islet', RIVER, 16, (0.12, 1)))


def build():
    painted = cleared(Image.open(MISSION / 'chatgpt/water-rocks.png'))
    found = boxes(painted)
    high = sorted(box for box in found if box[3] < painted.height * 0.4)
    low = sorted(box for box in found if box[3] >= painted.height * 0.4)
    for (sheet, named, colours, quiet), places in zip(SHEETS, (high, low)):
        pieces = [quieter(painted.crop(box), *quiet) for box in places[:len(named)]]
        parts = [(piece, (wide, round(wide * piece.height / piece.width))) for piece, (_, wide) in zip(pieces, named)]
        for (name, _), picture in zip(named, pixelized(sheet, parts, colours)):
            save(picture, f'dress/{name}.png')
            print(name, picture.size)


if __name__ == '__main__':
    build()
