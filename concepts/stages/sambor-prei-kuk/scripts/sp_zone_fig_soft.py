"""The Fig Ruin's far layers softened by colour alone: a pixel set in a checkerboard of dither, or alone in
a field of one other colour, takes the colour round it, so the trunks and crowns behind read as soft
masses of colour beside the crisp single pixels of the ground in front, never as coarse grains.
Used by `sp_layers_east_fig.py` on `fig-mid` and `fig-near`."""
import numpy as np
from PIL import Image


def dedithered(image, passes=2):
    values = np.asarray(image.convert('RGBA')).copy()
    for _ in range(passes):
        values = _pass(values)

    return Image.fromarray(values, 'RGBA')


def _pass(values):
    packed = np.ascontiguousarray(values).view(np.uint32)[..., 0]
    up, down = np.roll(packed, 1, 0), np.roll(packed, -1, 0)
    left, right = np.roll(packed, 1, 1), np.roll(packed, -1, 1)
    # its four neighbours alike and it not: a grain of dither or a lone speck
    lone = (up == down) & (left == right) & (up == left) & (packed != up)

    # a stripe of dither: its neighbours alike across one way and it differs
    across = (left == right) & (packed != left) & ~lone & (up != down)
    out = packed.copy()
    out[lone] = up[lone]
    out[across] = left[across]
    solid = (values[..., 3] > 0) & (out.view(np.uint8).reshape(values.shape)[..., 3] > 0)

    return np.where(solid[..., None], out.view(np.uint8).reshape(values.shape), values)
