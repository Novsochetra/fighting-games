"""The elephant's trees stand in one painting, roots in each other's walls: each tree gets a painting with its
neighbours taken away. `~/flux3-env/bin/python pk_elephant_trees.py`"""
from PIL import Image

from pk_art import raw_path

AWAY = {
    'frangipani': ((484, 590, 860, 1024), (560, 470, 860, 1024)),
    'tall-tree': ((0, 0, 830, 1024), (780, 560, 932, 1024), (986, 560, 1536, 1024), (1146, 0, 1536, 1024), (0, 862, 1536, 1024)),
    'root-wall': ((0, 0, 1146, 1024), (0, 0, 1180, 560), (1466, 480, 1536, 606), (0, 888, 1536, 1024)),
}

if __name__ == '__main__':
    for name, boxes in AWAY.items():
        picture = Image.open(raw_path('elephant/trees')).convert('RGB')
        for box in boxes:
            picture.paste((255, 0, 255), box)
        picture.save(raw_path(f'elephant/{name}'))
