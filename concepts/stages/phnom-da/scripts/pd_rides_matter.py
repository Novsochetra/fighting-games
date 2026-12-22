"""The matter the rides' shafts are built of: the zones' own stones (their tile kits' fields), laid
over a picture of any size on the same world columns and rows, each stone knowing its own middle, so
a shaft is cut, shaded and lit by whole stones and never by a ruled line.

Everything stays in tones of a ramp (0 the darkest) until `lay_matter` puts colours to it.
"""
import numpy as np

from pd_kit_matter import calmed, cells, noise, ramp, shaded


def middles(field):
    """Each stone's middle in its own wrapped tile."""
    stone = field['stone']
    height, width = stone.shape
    rows, columns = np.mgrid[0:height, 0:width]
    count = np.bincount(stone.ravel(), minlength=field['count'])

    def mean(values, size):
        turn = np.exp(2j * np.pi * values.ravel() / size)
        real = np.bincount(stone.ravel(), turn.real, field['count'])
        imag = np.bincount(stone.ravel(), turn.imag, field['count'])

        return np.angle(real + 1j * imag) / (2 * np.pi) * size % size

    return mean(columns, width), mean(rows, height), np.maximum(count, 1)


def spread(field, tones, size, start=(0, 0)):
    """The tile laid over a `size` picture from its pixel `start`: the tones, and for every pixel the
    middle of the stone it belongs to, in the picture's own pixels."""
    width, height = size
    tall, wide = tones.shape
    column, row = (np.arange(width) + start[0]) % wide, (np.arange(height) + start[1]) % tall
    stone = field['stone'][np.ix_(row, column)]
    middle_x, middle_y, _ = middles(field)
    off_x = (column[None] - middle_x[stone] + wide / 2) % wide - wide / 2
    off_y = (row[:, None] - middle_y[stone] + tall / 2) % tall - tall / 2
    y, x = np.mgrid[0:height, 0:width]

    return dict(tones=tones[np.ix_(row, column)], x=x - off_x, y=y - off_y)


def edges(solid):
    """Where a mass ends: its pixels with clear air on their left, right, above and below."""
    pad = np.pad(solid, 1, mode='edge')

    return dict(
        left=solid & ~pad[1:-1, :-2], right=solid & ~pad[1:-1, 2:],
        over=solid & ~pad[:-2, 1:-1], under=solid & ~pad[2:, 1:-1],
    )


def near(mask, reach):
    """How close each pixel is to the mask: 1 on it, falling to 0 at `reach` pixels."""
    far = np.where(mask, 0.0, 1e3)
    for axis in (0, 1):
        for _ in range(reach):
            far = np.minimum(far, np.minimum(np.roll(far, 1, axis), np.roll(far, -1, axis)) + 1)

    return np.clip(1 - far / reach, 0, 1)


def lay_matter(out, tones, colours, where):
    """Tones onto their ramp, in the picture `out`, where `where` says."""
    steps = np.clip(np.nan_to_num(tones).round().astype(int), 0, len(colours) - 1)
    out[where, :3] = colours[steps[where]]
    out[where, 3] = 255

    return out


__all__ = ['calmed', 'cells', 'edges', 'lay_matter', 'near', 'noise', 'ramp', 'shaded', 'spread']
