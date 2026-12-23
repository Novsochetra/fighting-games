"""The raiders' krama tied to their tower at the Rubble Field's end."""
import numpy as np
from PIL import Image

from bm_props_matter import blank, painted
from bm_props_parts import girt

# the cloth, and the cane it is tied round
FLAG, POLE = (20, 14), 9


def krama(frame):
    """A checked krama tied by two corners to a pole, a wave running out along it."""
    width, tall = FLAG
    out = blank(width + POLE + 1, tall + 8)
    for x in range(width):
        wave = 2.6 * (x / width) * np.sin(x / 3.4 - frame * np.pi / 2)
        top, foot = round(3 + wave + x * 0.1), round(3 + tall - 3 + wave * 1.3 - x * 0.12)
        lit = 0.6 + 0.22 * np.cos(x / 3.4 - frame * np.pi / 2)
        for y in range(top, foot + 1):
            check = (x // 3 + (y - top) // 3) % 2
            edge = y in (top, foot) or x == width - 1
            out.light[y, x + POLE], out.ink[y, x + POLE] = 0.12 if edge else lit + (0.16 if check else -0.12), 'krama'

    for row in (4, tall - 1):
        girt(out, row, 0, POLE + 1, thick=2)

    # it blows out to the left of its pole, over the open air
    return painted(out, 'field').transpose(Image.Transpose.FLIP_LEFT_RIGHT)


DRESS = {f'field-krama-{i}': lambda i=i: krama(i) for i in range(4)}
