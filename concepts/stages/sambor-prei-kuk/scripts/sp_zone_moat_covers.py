"""The moat's door-frame cover, recomposed from its painting: sp_covers.py takes it from here.

    fallen_doorframe()   the painted door frame come down: its sill on the ground, one jamb leaning, the
                         other broken off half way, the lintel fallen across them onto a heap of the
                         brick that filled it; warm sandstone
"""
import numpy as np
from PIL import Image

from sp_dress_kit import piece, toned, trimmed

SANDSTONE = (208, 170, 116)


def parts(frame):
    """the painted frame's sill, jambs, lintel and brick fill, by where they lie in its 69 x 40"""
    width, height = frame.size

    return {
        'lintel': frame.crop((0, 0, width, 11)),
        'left': frame.crop((0, 0, 9, height)),
        'right': frame.crop((width - 9, 16, width, height)),
        'sill': frame.crop((5, height - 11, width - 5, height)),
        'fill': frame.crop((9, 11, width - 9, 29)),
    }


def heap(fill, width, tall):
    """the bricks that filled it, fallen into a slope from the leaning jamb down to the broken one"""
    fill = toned(fill, 0.62, 0.86)
    values = np.asarray(fill.crop((0, 0, width, tall))).copy()
    for x in range(width):
        top = int(tall * (0.15 + 0.75 * x / width)) + (x * 7 % 3)
        values[:top, x, 3] = 0

    return Image.fromarray(values, 'RGBA')


def broken_top(image, seed=3):
    values = np.asarray(image).copy()
    rng = np.random.default_rng(seed)
    for x in range(values.shape[1]):
        values[:int(rng.integers(0, 4)), x, 3] = 0

    return Image.fromarray(values, 'RGBA')


def fallen_doorframe():
    frame = piece('sp-hide-doorframe', None, 'mo', height=40, sat=0.7, light=0.98)
    frame = toned(frame, air=SANDSTONE, share=0.22)
    bits = parts(frame)
    out = Image.new('RGBA', (70, 46))

    out.alpha_composite(heap(bits['fill'], 50, 18), (10, 17))
    out.alpha_composite(broken_top(bits['right']), (55, 46 - 11 - bits['right'].height + 2))
    left = bits['left'].rotate(-9, expand=True, resample=Image.Resampling.NEAREST)
    out.alpha_composite(left, (2, 46 - 11 - left.height + 3))

    lintel = bits['lintel'].rotate(-19, expand=True, resample=Image.Resampling.NEAREST)
    out.alpha_composite(lintel, (3, 4))
    out.alpha_composite(bits['sill'], (6, 46 - 11))

    return trimmed(out)
