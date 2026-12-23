"""The shade a length of the old road throws down: on what it lies on, further down the side away from the sun
the further out to the right it falls, and on the moat between its feet."""
import numpy as np
from PIL import Image

from bm_scene_crossing_parts import WATERS

# rows of it on the side where the sun comes in under the deck, and a row more every so many columns
LEAST, SLANT = 3, 3.4


def shaded_heads(stones, top, middle, half):
    """On a capital and the shaft under it, from the row `top`, as far to both sides as `half`."""
    for x in range(middle - half, middle + half + 1):
        deep = LEAST + round((x - middle + half) / SLANT)
        stones.add(slice(top, top + deep), slice(x, x + 1), -1.5)
        stones.add(slice(top + deep, top + deep + 1), slice(x, x + 1), -0.7)


def shaded_water(image, line, span, seed):
    """Under a finished picture, where its water still shows through: dark strokes from one foot to the next,
    closest where the deck is right over them, torn at both ends."""
    out, random = np.zeros((image.height, image.width, 4), np.uint8), np.random.default_rng(seed)
    first, last = span
    for row in range(line - 5, min(image.height, line + 9)):
        off = abs(row - line - 1)
        x = first + int(random.integers(0, 4 + off))
        while x < last - off:
            long = int(random.integers(9, 24)) - off
            out[row, x:min(x + long, last - off // 2)] = (*WATERS[1 if off < 3 else 2], 255)
            x += long + int(random.integers(0, 3)) + off // 2

    under = Image.fromarray(out)
    under.alpha_composite(image)

    return under
