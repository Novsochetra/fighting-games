"""The road's own trees, on a layer that goes with the road, so the wind can stir their crowns.

    road-trees.png

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python road_trees_near.py
"""
from PIL import Image

from sd_art import CACHE, put, save

WIDTH, HEIGHT = 1452, 216
# each tree's left edge and the row it stands on; both a little into the ground that is drawn over them
TREES = [('palm-pair', 182, 188), ('banana', 437, 182), ('palm-low', 640, 134)]

if __name__ == '__main__':
    layer = Image.new('RGBA', (WIDTH, HEIGHT))
    for name, x, foot in TREES:
        put(layer, Image.open(CACHE / f'done-{name}.png').convert('RGBA'), x, foot)

    save(layer, 'road-trees.png')
