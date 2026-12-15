"""One autotile painting (`kk-auto-<material>-<block|ring|strip>`), keyed off its magenta ground,
and the stone grid it was painted on: the dark joints between its cells, found as the darkest
evenly spaced lines across the block's body.
"""
import sys
from pathlib import Path

import numpy as np
from scipy import ndimage

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from kk_key import keyed  # noqa: E402

NOTES = HERE.parents[1] / 'autotile-notes'


def source(name):
    image = keyed(name)

    return np.asarray(image, dtype=np.float64)


def solid_box(values, share=0.5):
    # the block's own box: the biggest solid part, its rows and columns mostly solid
    alpha = values[..., 3] > 128
    labels, count = ndimage.label(alpha)
    sizes = ndimage.sum(alpha, labels, range(1, count + 1))
    block = labels == (int(np.argmax(sizes)) + 1)
    rows = np.where(block.mean(axis=1) > share * block.mean(axis=1).max())[0]
    columns = np.where(block.mean(axis=0) > share * block.mean(axis=0).max())[0]

    return int(columns[0]), int(rows[0]), int(columns[-1]) + 1, int(rows[-1]) + 1


def darkness(values, box, axis):
    left, top, right, bottom = box
    body = values[top:bottom, left:right, :3].mean(axis=2)
    solid = values[top:bottom, left:right, 3] > 128
    light = np.where(solid, body, np.nan)

    return -np.nanmean(light, axis=axis)


def joints(profile, count, start, end):
    # `count` cells between start and end: the pitch and offset whose inner lines are darkest
    best, span = None, end - start
    for pitch in np.arange(span / count * 0.92, span / count * 1.08, 0.5):
        for shift in np.arange(-pitch * 0.15, pitch * 0.15, 0.5):
            lines = [start + shift + k * pitch for k in range(1, count)]
            if lines[-1] + 3 >= len(profile):
                continue

            score = np.mean([profile[int(round(x)) - 2:int(round(x)) + 3].max() for x in lines])
            if best is None or score > best[0]:
                best = (score, pitch, start + shift)

    return best[1], best[2]


def refined(profile, guess, radius):
    low, high = int(max(0, guess - radius)), int(min(len(profile), guess + radius + 1))

    return low + int(np.argmax(profile[low:high]))


def grid_of(values, box, columns, rows):
    # the block's edges and every joint between: the outer edges are the block's own outline, the
    # top course is one pitch tall over its joint (its grass lies over that), the rest are found
    left, top, right, bottom = box
    across = np.nan_to_num(darkness(values, box, 0), nan=-255)
    down = np.nan_to_num(darkness(values, box, 1), nan=-255)
    pitch_x, x0 = joints(across, columns, 0, right - left)
    pitch_y, y0 = joints(down[::-1], rows, 0, bottom - top)
    inner_x = [left + refined(across, x0 + k * pitch_x, pitch_x * 0.1) for k in range(1, columns)]
    from_bottom = [bottom - top - (y0 + k * pitch_y) for k in range(1, rows)]
    inner_y = sorted(top + refined(down, y, pitch_y * 0.1) for y in from_bottom)
    xs = [left, *inner_x, right]
    ys = [inner_y[0] - pitch_y, *inner_y, bottom]

    return xs, ys, (pitch_x, pitch_y)
