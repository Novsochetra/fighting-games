"""How the Four Pools' painted stones are laid: kerbs and footings to a length, whole ends kept, corner
stacks and slabs on their rows, all in the zone's offsets and rises.
"""
import numpy as np

from np_layers_temple_kit import image, pixels

# the picture's first offset, its width, and the screen row the lake's bed rises are counted from
LEFT, WIDE, GROUND = -152, 1304, 184


def row_of(rise):
    return GROUND - rise


def set_at(out, piece, offset, row):
    """A piece with its left edge at an offset, its first row at `row`, what leaves the picture cut."""
    x, y = offset - LEFT, row
    crop = piece.crop((max(-x, 0), max(-y, 0), min(piece.width, out.width - x), min(piece.height, out.height - y)))
    out.alpha_composite(crop, (max(x, 0), max(y, 0)))


def ending_at(out, piece, offset, row):
    set_at(out, piece, offset - piece.width, row)


def meeting(left, right, wide, near=0.5):
    """Where a left part and a right part of one painting change over best in `wide` columns: the column
    at which the two agree most, as they do at a joint."""
    values = left.astype(int), right.astype(int)
    shift = right.shape[1] - wide
    low, high = max(int(wide * (0.5 - near / 2)), 2, -shift + 2), min(int(wide * (0.5 + near / 2)), left.shape[1] - 2, wide - 2)
    costs = [np.abs(values[0][:, x - 1:x + 2] - values[1][:, x + shift - 1:x + shift + 2]).sum() for x in range(low, max(high, low + 1))]

    return low + int(np.argmin(costs)), shift


def to_length(piece, wide, near=0.5):
    """A strip shortened to `wide`, both of its own ends kept."""
    if wide >= piece.width:
        return piece

    values = pixels(piece)
    at, shift = meeting(values, values, wide, near)

    return image(np.concatenate([values[:, :at], values[:, at + shift:]], axis=1))


def field(out, brick, spans, start=(0, 0)):
    """Brick in the zone's own rows under each span `(from, to, rise)`; `start` picks its stones."""
    values, stones = pixels(out), pixels(brick)
    for first, last, rise in spans:
        columns = np.arange(max(first, LEFT), min(last, LEFT + WIDE))
        rows = np.arange(row_of(rise), out.height)
        values[rows[:, None], columns - LEFT] = stones[(rows[:, None] + start[1]) % brick.height, (columns + start[0]) % brick.width]

    out.paste(image(values))
