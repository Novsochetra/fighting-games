"""How large ChatGPT painted him in each pose, by the length and the thickness of the green glass of his fuel tank, which is
of metal and never changes, whichever way it is turned."""
import numpy as np
from PIL import Image

from brute_poses import NAMES, grown, halves
from sd_art import labelled


def glass(picture):
    rgba = np.asarray(picture).astype(int)
    green = (rgba[..., 1] > rgba[..., 2] * 2.2) & (rgba[..., 1] > 95) & (rgba[..., 3] > 0)
    labels, count = labelled(grown(green, 10))
    joined = np.where(green, labels, 0)
    rows, columns = np.indices(green.shape)
    best = None
    for one in range(1, count + 1):
        mine = joined == one
        if mine.sum() > 1500 and columns[mine].mean() > picture.width * 0.6:
            row = rows[mine].mean()
            best = min(best or (1e9, None), (row, one))

    return np.argwhere(joined == best[1]).astype(float)


def measured(points):
    flat = points - points.mean(0)
    _, axes = np.linalg.eigh(np.cov(flat.T))
    spread = [np.subtract(*np.percentile(flat @ axes[:, i], [98, 2])) for i in (1, 0)]

    return [*spread, len(points) ** 0.5]


if __name__ == '__main__':
    found = {name: half for number in NAMES for name, half in zip(NAMES[number], halves(number))}
    first = None
    for name, picture in found.items():
        # his glass is out; he is painted as large as the pose beside him
        if name == 'dead':
            continue

        size = measured(glass(picture))
        first = first or size
        print(f'{name:10} length %.2f  thick %.2f  area %.2f' % tuple(a / b for a, b in zip(size, first)), np.round(size))
