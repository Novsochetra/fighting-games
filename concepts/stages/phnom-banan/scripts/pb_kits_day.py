"""What finishes a kit's pictures; the kits themselves are painted (pb_painted_kit.py, pb_bridge_kit.py)."""

import numpy as np
from PIL import Image

from pb_art import labelled


def hanging(fringe):
    """A fringe down to its lowest tip, without the specks that hold on to nothing."""
    out = fringe.copy()
    labels, count = labelled(out[..., 3] > 0)
    for label in range(1, count + 1):
        rows, columns = np.nonzero(labels == label)
        inside = columns.min() > 0 and columns.max() < out.shape[1] - 1
        if inside and rows.min() > 5:
            out[labels == label] = 0
    painted = np.flatnonzero((out[..., 3] > 0).any(1))

    return Image.fromarray(out[:painted[-1] + 1])
