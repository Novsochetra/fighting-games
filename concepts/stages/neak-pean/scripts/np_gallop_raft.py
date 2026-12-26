"""The heroes' raft, from chatgpt/rework/g-raft.png: two sheet px to a world px, its deck's row and its
roof where gallop-boats.js has them. Its pure black lines were made dark brown by hand after the cut, so
`set_back` is laid on the picture as it is and the cut itself is not made again."""
import numpy as np
from PIL import Image

from np_art import GAME, graded, trimmed
from np_gallop_own import REWORK, own_pixels

BOATS = GAME / 'sprites/boats'
SIZE = 3.8
# a little less fire in the clay and the bamboo, for a silver morning
LIGHT = {'multiply': (0.95, 0.97, 0.95), 'saturation': 0.86}

# what stands on the deck behind whoever fights there: the jars at the stern, the two posts under the thatch
# with their feet, the basket. A step darker than the planks, so a raider reads before it
BEHIND = [
    (40, 58, 91, 88), (43, 88, 68, 91), (69, 88, 89, 91),
    (183, 36, 208, 88), (185, 88, 199, 94), (288, 36, 307, 88), (291, 88, 306, 94),
    (318, 58, 365, 88), (320, 88, 363, 93),
]
SHADE = {'multiply': (0.81, 0.79, 0.79), 'saturation': 0.88}


def without_plum(picture):
    """The painter's darkest shade leans to plum, which this lake has none of: its blue comes down to
    its green, so it is brown."""
    pixels = np.asarray(picture).copy()
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))
    plum = (red > green) & (blue > green)
    pixels[..., 2] = np.where(plum, green, blue)

    return Image.fromarray(pixels)


def long_raft():
    return without_plum(graded(trimmed(own_pixels(REWORK / 'g-raft.png', SIZE)), **LIGHT))


def set_back(raft):
    for box in BEHIND:
        raft.paste(graded(raft.crop(box), **SHADE), box[:2])

    return raft


if __name__ == '__main__':
    set_back(long_raft()).save(BOATS / 'np-raft.png', optimize=True)
