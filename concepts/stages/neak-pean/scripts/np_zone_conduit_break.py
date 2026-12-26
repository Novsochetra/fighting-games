"""Where the Conduit's roof has fallen in between the raiders' vault and the squeeze: the wall of the break, a little
day on it from over the screen's top, and the roots that come down through it (chatgpt/rework/d-roof-hole). The two
broken ends of the vault (np_zone_conduit_vault.py) are laid before it."""
import numpy as np

from np_zone_conduit_cells import art
from np_zone_conduit_floor import laid
from np_zone_conduit_ground import FROM, TALL, TO

WIDE, COLOURS = 128, 40
# the offset of its first column; its first row that is stone and no edge of the painting
AT, TOP = 304, 7
# the painter's colours in the drain's jade shade, as its wall behind has them, and how much of them is left before the
# dark, by the rows it lies under the screen's top
KEPT, SHADE, DARK = 0.6, np.array((0.72, 0.76, 0.66)), np.array((14, 38, 40), float)
LIGHT = ([0, 10, 26, 44, 62], [1, 0.9, 0.62, 0.42, 0.3])


def broken_through():
    canvas = np.zeros((TALL, TO - FROM, 4), np.uint8)
    laid(canvas, art('d-roof-hole', WIDE, COLOURS)[TOP:], AT, 0)

    colour = canvas[..., :3].astype(float)
    grey = (colour @ (0.3, 0.59, 0.11))[..., None]
    shaded = (grey + (colour - grey) * KEPT) * SHADE
    left = np.interp(np.arange(TALL), *LIGHT)[:, None, None]
    canvas[..., :3] = np.where(canvas[..., 3:] > 0, DARK + (shaded - DARK) * left, 0).clip(0, 255).round()

    return canvas
