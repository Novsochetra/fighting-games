"""Moves the Yard's tree on its brick plinth out of the trunks layer (yard-trunks.png) onto the road.

On the layer it slid past at half the road's speed, so nobody could stand on its bricks; as a
piece of dressing (dress/brick-tree.png) it stands still in the Yard's trench and its plinth is a
ledge. It reads the layer as first committed, so it can run again: `python3 yard_brick_tree.py`.
"""
import subprocess
from io import BytesIO
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
FOLDER = 'apps/web/games/steel-and-dust/assets/backdrops/ta-prohm'
FIRST = '14d2c0e8'
# the tree's columns on the layer
TREE = (400, 538)
CLEAR = (0, 0, 0, 0)


def first_layer():
    path = f'{FOLDER}/yard-trunks.png'
    blob = subprocess.run(['git', 'show', f'{FIRST}:{path}'], capture_output=True, check=True, cwd=HERE).stdout

    return Image.open(BytesIO(blob)).convert('RGBA')


def main():
    layer = first_layer()
    left, right = TREE
    tree = layer.crop((left, 0, right, layer.height))
    layer.paste(CLEAR, (left, 0, right, layer.height))

    out = HERE.parents[3] / FOLDER
    tree.crop(tree.getbbox()).save(out / 'dress/brick-tree.png')
    layer.save(out / 'yard-trunks.png')
    print('brick-tree', tree.size)


if __name__ == '__main__':
    main()
