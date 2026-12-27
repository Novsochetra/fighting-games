"""What lets light into the left hall, out of ChatGPT's first scene as it is painted: the window with its turned bars and the
water that burns in the evening behind them. `pk_hall_painted_halls.py` saves it."""
import numpy as np

from pk_hall_painted_keep import SCREEN
from pk_wall_painted_cut import cut, lay_on

# the window with the dark line round it, and its first column and row on the screen
SCENE, WINDOW, WINDOW_AT = 'gal-scene', (123, 142, 162, 177), (126, 141)


def window():
    return lay_on(np.zeros(SCREEN), cut(SCENE, WINDOW), *WINDOW_AT)
