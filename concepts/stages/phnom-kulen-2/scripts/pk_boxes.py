"""Where each thing stands in a painting, for the cut lists: `python pk_boxes.py market/barge market/rafts`"""
import sys

import numpy as np
from PIL import Image

from pk_art import cleared, grown, labelled, raw_path

EVERY = 4
SMALLEST = 60

if __name__ == '__main__':
    for name in sys.argv[1:]:
        whole = cleared(Image.open(raw_path(name)))
        small = whole.resize((whole.width // EVERY, whole.height // EVERY), Image.NEAREST)
        solid = np.asarray(small)[..., 3] > 0
        labels, count = labelled(grown(solid, 1))
        for label in range(1, count + 1):
            rows, columns = np.nonzero((labels == label) & solid)
            if len(rows) > SMALLEST:
                box = columns.min(), rows.min(), columns.max() + 1, rows.max() + 1
                print(name, tuple(int(side) * EVERY for side in box))
