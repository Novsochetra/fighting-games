"""Firm colours for the frames of one animal at once, so that none of them changes its tone from frame to
frame; `settled` of np_settle.py does it for one picture alone.

    from np_settle_together import settled_together
    pictures = settled_together({'dress/hen-0': first, 'dress/hen-1': second}, near=0.03)
"""
import numpy as np
from PIL import Image

from np_settle import NEAR, firm


def settled_together(pictures, near=NEAR):
    pixels = {name: np.asarray(picture.convert('RGBA')).copy() for name, picture in pictures.items()}
    solid = {name: one[..., 3] > 0 for name, one in pixels.items()}
    every = np.concatenate([one[solid[name]][:, :3] for name, one in pixels.items()])
    colours, index, counts = np.unique(every, axis=0, return_inverse=True, return_counts=True)
    firmed = colours[firm(colours, counts, near)][index.reshape(-1)]
    start = 0
    for name, one in pixels.items():
        end = start + int(solid[name].sum())
        one[solid[name], :3] = firmed[start:end]
        start = end

    return {name: Image.fromarray(one) for name, one in pixels.items()}
