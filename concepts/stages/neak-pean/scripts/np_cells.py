"""A thing the painter drew small, in the game's own pixels: each cell of the painting takes the one of its few
tones that fills most of it, so an edge stays an edge and a thin line a line."""
import numpy as np
from PIL import Image

from np_art import grown, labelled

STEP = 4


def toned(path, tones):
    """The number of the tone each px of the painting is nearest to, from 1 on; 0 is its pink backdrop."""
    pixels = np.asarray(Image.open(path).convert('RGB')).astype(int)
    nearest = np.stack([np.abs(pixels - np.array(tone)).sum(-1) for tone in tones]).argmin(0) + 1
    pink = np.minimum(pixels[..., 0], pixels[..., 2]) - pixels[..., 1] > 70

    return np.where(pink, 0, nearest)


def things(tones, large, rows):
    """Each thing on its own, row after row, left to right; what has fewer painted px than `large` is a crumb."""
    labels, count = labelled(grown(tones[::STEP, ::STEP] > 0, 1))
    boxes = []
    for label in range(1, count + 1):
        down, across = np.nonzero(labels == label)
        if len(down) * STEP * STEP > large:
            boxes.append([edge * STEP for edge in (down.min(), down.max() + 1, across.min(), across.max() + 1)])

    band = tones.shape[0] / rows
    boxes.sort(key=lambda box: (int((box[0] + box[1]) / 2 / band), box[2]))

    return [tones[top:foot, left:right] for top, foot, left, right in boxes]


def cut(tones, cell, weights, down, across):
    held = np.pad(tones, ((down, cell), (across, cell)))
    rows, columns = held.shape[0] // cell, held.shape[1] // cell
    blocks = held[:rows * cell, :columns * cell].reshape(rows, cell, columns, cell).swapaxes(1, 2)
    shares = np.stack([(blocks == tone).mean((2, 3)) for tone in range(len(weights))], -1)

    return (shares * weights).argmax(-1), shares.max(-1).mean()


def reduced(tones, cell, weights):
    """`cell` painted px to one, as the numbers of its tones: where the cells start is tried in steps, and the
    clearest cut kept. `weights`, the backdrop's first: a thin line needs more than its share."""
    tries = [(down, across) for down in range(0, cell, 2) for across in range(0, cell, 2)]
    found, _ = max((cut(tones, cell, np.array(weights), *start) for start in tries), key=lambda one: one[1])
    rows, columns = np.nonzero(found)

    return found[rows.min():rows.max() + 1, columns.min():columns.max() + 1]


def painted(numbers, tones):
    palette = np.array([(0, 0, 0, 0), *((*tone, 255) for tone in np.round(tones))], np.uint8)

    return palette[numbers]
