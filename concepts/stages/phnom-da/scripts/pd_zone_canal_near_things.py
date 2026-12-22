"""What stands in the middle water of the old canal and moves: the banana by the landing, bent by the
wind frame by frame."""
import numpy as np
from PIL import Image

from pd_art import graded
from pd_back_water_kit import aired
from pd_back_water_pieces import thing

AIR = (128, 150, 156)


def rained(name, across, share=0.12):
    return aired(graded(thing(name, across), (0.74, 0.84, 0.88), 0.78), AIR, share, share + 0.08)


BANANA = (664, 176)
# how far the wind has the banana's crown, frame by frame: always toward the storm's lee, and more
# in the gusts
BEND = [0, 1, 2, 3, 2, 1]


def banana():
    return rained('banana-b', 58, 0.12)


def bent(picture, lean):
    """Each row pushed to the right by `lean` at the top, none at the foot: the stem bows, the
    leaves go furthest."""
    pixels = np.array(picture)
    out = np.zeros((pixels.shape[0], pixels.shape[1] + 4, 4), np.uint8)
    for row in range(pixels.shape[0]):
        rise = 1 - row / (pixels.shape[0] - 1)
        out[row, round(lean * rise ** 1.4):][:pixels.shape[1]] = pixels[row]

    return out


def banana_sway():
    """Its frames side by side, as the flow of the layer `canal-near-sway` at column
    BANANA[0] + SHIFT, its foot on BANANA[1]."""
    plant = banana()

    return Image.fromarray(np.concatenate([bent(plant, lean) for lean in BEND], 1))
