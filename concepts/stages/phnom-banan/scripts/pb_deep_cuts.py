"""Where the Deep's crystals lie in their painting, in game pixels, as if it were 400 wide or as wide as told; and those
spots cut out as they were painted."""
import numpy as np
from PIL import Image

from pb_art import cleared
from pb_layers_cave_kit import source_of

WIDE = 400
CRYSTALS = {
    'aqua-great': ((67, 49, 102, 109), 300), 'aqua-fan': ((240, 96, 279, 145),),
    'aqua-small': ((10, 119, 35, 145),), 'honey-tall': ((46, 97, 82, 145),),
    'aqua-hang': ((195, 83, 232, 133),), 'honey-hang': ((289, 82, 329, 134),),
}


def crop_of(painting, place):
    """The painted spots of a place, and how many of them make one game pixel."""
    box, *wide = place
    picture = cleared(Image.open(source_of(painting)))
    spots = picture.width / (wide[0] if wide else WIDE)

    return np.asarray(picture.crop([round(side * spots) for side in box])).copy(), round(spots)
