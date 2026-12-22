"""The village's small things: a rope rail at a deck's end, the lamp on its post, a low table."""
import numpy as np
from PIL import Image

from pd_art import BACKDROPS
from pd_zone_village_houses import krama
from pd_zone_village_matter import INK, blank, box, cane, lashing, lay, letters
from pd_zone_village_water import TIMBER, stilt

ROPE = [(88, 72, 50), (150, 126, 84), (196, 172, 120)]


def rail(width, height=20):
    """Two short posts and the rope that sags between them, a rag of krama tied to it."""
    canvas = blank(width, height)
    for left in (1, width - 5):
        cane(canvas, left, 1, left + 3, height, 3, 10)
        box(canvas, left - 1, 1, left, height, INK)
        box(canvas, left + 3, 1, left + 4, height, INK)
        box(canvas, left, 0, left + 3, 1, INK)
    for x in range(4, width - 5):
        y = 4 + round(5 * np.sin(np.pi * (x - 4) / (width - 9)))
        canvas[y, x] = (*ROPE[2 if x % 3 else 1], 255)
        canvas[y + 1, x] = (*ROPE[0], 255)
    lashing(canvas, 1, 3, 3, 3)
    lashing(canvas, width - 5, 3, 3, 3)

    return canvas


def lamp_post(height=58):
    """A short post with an arm over the water, the village's own lantern hung from it: its flame is
    at (8, 27)."""
    canvas = blank(30, height)
    stilt(canvas, 21, 1, height, 6)
    box(canvas, 21, 0, 27, 1, INK)
    for row, colour in enumerate((INK, TIMBER[5], TIMBER[3], INK)):
        box(canvas, 5, 4 + row, 21, 5 + row, colour)
    for i in range(7):
        box(canvas, 14 + i, 14 - i, 16 + i, 16 - i, TIMBER[3])
        box(canvas, 14 + i, 16 - i, 16 + i, 17 - i, INK)
    lashing(canvas, 21, 4, 6, 4)
    lay(canvas, np.asarray(Image.open(BACKDROPS / 'dress/lantern-0.png').convert('RGBA')), 0, 6)

    return canvas


BOWL = ['kkkkkkk', 'kllmmdk', '.kmmdk.', '..kkk..']
BOWL_INKS = {'k': INK, 'l': (196, 186, 160), 'm': (150, 140, 118), 'd': (100, 92, 80)}


def low_table(width=32, height=16):
    """A low table on its legs, a folded krama and a bowl on its top; plainly a table from the side."""
    canvas = blank(width, height)
    box(canvas, 0, 6, width, 7, INK)
    box(canvas, 1, 7, width - 1, 8, TIMBER[5])
    box(canvas, 1, 8, width - 1, 9, TIMBER[3])
    box(canvas, 2, 9, width - 2, 10, INK)
    for left in (3, width - 7):
        box(canvas, left, 10, left + 4, height - 2, INK)
        box(canvas, left + 1, 10, left + 3, height - 2, TIMBER[3])
        box(canvas, left + 1, 10, left + 2, height - 2, TIMBER[4])
    folded = krama(14, 4)
    lay(canvas, folded, 4, 2)
    box(canvas, 3, 2, 4, 6, INK)
    box(canvas, 18, 2, 19, 6, INK)
    box(canvas, 4, 1, 18, 2, INK)
    lay(canvas, letters(BOWL, BOWL_INKS), 22, 2)
    canvas[height - 2, 1:width - 1] = (12, 16, 20, 150)
    canvas[height - 1, 3:width - 3] = (12, 16, 20, 90)

    return canvas
