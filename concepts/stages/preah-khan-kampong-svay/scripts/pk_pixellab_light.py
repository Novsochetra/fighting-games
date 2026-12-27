"""What the pool shows of the three oil cups before the last tower (`gallery/gleam-cups`): the painter's own strokes under the
lamp of `gal-last-tower`, which PixelLab made shimmer as the ripples pass (`pixellab/light`), taken off their dark water.

    ~/flux3-env/bin/python pk_pixellab_light.py
"""
import numpy as np

from pk_hall_painted_court_path import PATH
from pk_pixellab_strips import painted
from pk_wall_painted_cut import LUMA
from pk_wall_painted_save import save

BEATS = 4
# the rows of the canvas that are seen between the kerb and the foot of the screen
ROWS = (0, 2, 36, 22)
# how light the water between the strokes is at the most, and where each of the path's next colours begins
WATER, STEPS = 52, (74, 98, 122)


def long_enough(on):
    """No pixel stands alone in its row."""
    beside = np.pad(on, ((0, 0), (1, 1)))

    return on & (beside[:, :-2] | beside[:, 2:])


def strokes(beat):
    art = painted(f'light/shimmer-{beat}', ROWS)
    light = art[..., :3] @ LUMA
    on = long_enough(light > WATER)

    return np.dstack([np.array(PATH, float)[np.searchsorted(STEPS, light)], on * 255.0]) * on[..., None]


if __name__ == '__main__':
    for beat in range(BEATS):
        save(f'gleam-cups-{beat}', done := strokes(beat), len(PATH), 'gallery')
    print('gleam-cups', done.shape[1], 'x', done.shape[0])
