"""The raiders' planks seen on their ends: boards of every width, close together, a brown joint between two; one
has sagged, one is split, here and there an old grey one, and in places a board is gone."""
import numpy as np

from bm_kit_timber import GREY, HONEY, put

# the light of the first two rows is the atlas's
FIRST = 2
# the bearer begins under the deepest of them
DEEPEST = 8


def boards(long, random):
    """(first column, how wide, how deep, how it is) for every board of a walk line."""
    out, at, last = [], 0, 0
    while at < long:
        wide = int(random.choice([size for size in (6, 7, 9, 11, 13, 16, 18) if abs(size - last) > 1]))
        if long - at - wide < 6:
            wide = long - at

        kind = random.choice(('plain', 'plain', 'nailed', 'split', 'grey', 'plain', 'nailed'))
        out.append((at, wide, int(random.choice((5, 6, 6, 7))), kind))
        at, last = at + wide, wide

    return out


def board(frame, spot, size, kind):
    """One board's end, `spot` its first column and the row of the walk line."""
    (left, top), (wide, tall) = spot, size
    y, x = np.mgrid[0:tall - FIRST, 0:wide]
    own = 4 + frame.random.uniform(-0.4, 0.4)
    grain = frame.grain[(y * 2 + top + left) % len(frame.grain), (x + left * 3) % frame.grain.shape[1]]
    out = own + np.where(grain > 0.4, 0.6, 0) - np.where(grain < -0.4, 0.8, 0)
    out = np.where(y == tall - FIRST - 1, own - 2, out)
    out = np.where(x == 0, own + 0.8, np.where(x == wide - 1, 1.2, out))
    if kind == 'nailed' and wide > 8:
        at = int(frame.random.integers(2, wide - 3))
        out[1, at], out[1, at + 1] = 0.6, 5.4

    if kind == 'split':
        at = int(frame.random.integers(2, wide - 2))
        out[:, at] = np.where(np.arange(tall - FIRST) < 4, 0.7, out[:, at])
        out[-1, at:at + 2] = 0.6

    put(frame, y + top + FIRST, x + left, out, GREY if kind == 'grey' else HONEY)


def walk(frame, ground):
    """The boards of every floor over the water and the rubble, and the dark between them and what bears them."""
    for edge in ground.tops:
        if edge.y + ground.skip > 200:
            continue

        for at, wide, tall, kind in boards(edge.right - edge.left, frame.random):
            columns = np.arange(edge.left + at, edge.left + at + wide) % ground.width
            frame.tones[edge.y + tall:edge.y + DEEPEST, columns] = 0.8
            board(frame, (edge.left + at, edge.y), (wide, tall), kind)
