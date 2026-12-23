"""The last of the day between the far trees and what stands before them: whole shapes of it, never crumbs. A gap too small to be
read as sky is closed with the leaves round it, on the strip of the far ring."""
import numpy as np
from PIL import Image

from bm_art import BACKDROPS, home_of
from bm_light import shifted
from bm_pieces import labelled
from bm_scene_sanctuary_seen import PAD, WIDE, play

# in the glow, from this row down, a gap has at least so many pixels
FROM, LEAST = 100, 45
# behind the fallen lintel the trees' edge has tongues of it as well: nothing there is open that is not so many wide and tall
BEAM, THICK = (262, 304), 6


def open_sky(far, before):
    """Where one sees past the ring, the stones and the trees in front of it, and all that stands in the court."""
    solid = np.asarray(far)[:, PAD:PAD + WIDE, 3] > 0
    for name in before:
        solid = solid | (np.asarray(Image.open(home_of(BACKDROPS / f'{name}.png')).convert('RGBA'))[:, PAD:PAD + WIDE, 3] > 0)

    return ~(solid | (play()[..., 3] > 0))


def crumbs(clear):
    labels, count = labelled(clear)
    sizes = np.bincount(labels.ravel(), minlength=count + 1)
    small = clear & (sizes[labels] < LEAST)
    broad = clear.copy()
    for axis in (0, 1):
        broad = np.all([np.roll(broad, -by, axis) for by in range(THICK)], 0)

    for axis in (0, 1):
        broad = np.any([np.roll(broad, by, axis) for by in range(THICK)], 0)

    columns = np.arange(WIDE)[None]
    small |= clear & ~broad & (columns >= BEAM[0]) & (columns < BEAM[1])
    small[:FROM] = False

    return small


def closed_up(far, before):
    """Each of them takes the colour of the leaf next to it, ring by ring from its edge."""
    pixels = np.asarray(far).copy()
    left = np.zeros(pixels.shape[:2], bool)
    left[:, PAD:PAD + WIDE] = crumbs(open_sky(far, before))
    left &= pixels[..., 3] == 0
    while left.any():
        solid = pixels[..., 3] > 0
        done = np.zeros_like(left)
        for down, right in ((1, 0), (0, 1), (0, -1), (-1, 0)):
            here = left & ~done & shifted(solid, down, right)
            pixels[here] = np.roll(pixels, (down, right), (0, 1))[here]
            done |= here

        if not done.any():
            break

        left &= ~done

    return Image.fromarray(pixels)
