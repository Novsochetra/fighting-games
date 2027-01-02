"""A ground plan drawn with a tile set of Pixelize, by Pixelize's own code, so a scene shows the true tiles.

    <pixelize>/.venv/bin/python pk_ground_plan.py 25 plan.txt ground.png

A row of the plan is 8 pixels tall, a letter 16 wide: # ground, . air, o a hole in a wall.
"""
import json
import sys
from pathlib import Path

from PIL import Image
from pk_corner import low_corners
from pixelize.tiles.making import wear_of
from pixelize.tiles.records import read_set
from pixelize.tiles.room.draw import draw_room
from pixelize.tiles.work import worn_files

SETS = Path.home() / '.pixelize/8791/tiles'

if __name__ == '__main__':
    number, plan, out = sys.argv[1:]
    folder = SETS / number
    tiles = read_set(json.loads((folder / 'set.json').read_text()))
    pictures = {name: Image.open(folder / f'{name}.png').convert('RGBA') for name in worn_files(tiles)}
    pictures['corner'] = low_corners(pictures['corner'])
    room = draw_room(wear_of(pictures, tiles.settings), Path(plan).read_text().split())
    room.image.save(out, optimize=True)
    print(room.image.size)
