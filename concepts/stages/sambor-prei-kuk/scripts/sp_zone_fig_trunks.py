"""The two tall trunks of the Fig Ruin's middle wood (`fig-mid.png`), painted as straight as posts: each bows a
little between its boughs and its roots, its bark swells and flakes along both sides, and the thin one keeps the
stub of a bough and a burl. On the painting's own pixels, for `sp_layers_east_fig.py`.
"""
import numpy as np
from PIL import Image

from sp_dress_kit import dice

# each trunk: a column inside it at its top and at its foot, the rows it is free of boughs and roots, how far it
# bows and to which side, and what has grown on its far side as (row, how far out on each row from there on)
TRUNKS = {
    'thin': dict(inside=(26, 25), rows=(24, 128), bow=-2.6, grown=[(42, (3, 4, 3, 2, 1, 1)), (69, (1, 1, 2, 2, 2, 2, 1, 1))]),
    'great': dict(inside=(45, 47), rows=(29, 118), bow=1.7, grown=[(58, (1, 1, 1, 2, 2, 2, 1, 1, 1))]),
}


def flakes(rows, rng):
    """how far each row's side stands out or in of the painted one: a few rows alike, then the next flake"""
    out = []
    last = 0
    while len(out) < rows:
        last = int(rng.choice([step for step in (-1, 0, 0, 0, 1) if step != last]))
        out += [last] * int(rng.integers(6, 18))

    return out[:rows]


def run_of(row, inside):
    """the trunk's first and last column on this row"""
    left = right = inside
    while left > 0 and row[left - 1, 3]:
        left -= 1

    while right < len(row) - 1 and row[right + 1, 3]:
        right += 1

    return left, right


def stretched(bark, out_left, out_right):
    """a side comes out or goes in behind its own outermost pixels, so its edge keeps its colour"""
    middle = len(bark) // 2
    west, east = bark[:middle], bark[middle:]
    west = np.concatenate([west[:1], np.repeat(west[1:2], out_left, axis=0), west[1:]]) if out_left >= 0 else np.delete(west, 1, axis=0)
    east = np.concatenate([east[:-1], np.repeat(east[-2:-1], out_right, axis=0), east[-1:]]) if out_right >= 0 else np.delete(east, -2, axis=0)

    return np.concatenate([west, east])


def bowed(values, trunk, rng):
    top, foot = trunk['rows']
    long = foot - top
    west, east = flakes(long, rng), flakes(long, rng)
    for row, out in ((row + i, out) for row, steps in trunk['grown'] for i, out in enumerate(steps)):
        west[row - top] = out

    for i in range(long):
        y = top + i
        left, right = run_of(values[y], round(float(np.interp(i, (0, long), trunk['inside']))))
        bark = stretched(values[y, left:right + 1].copy(), west[i], east[i])
        aside = round(trunk['bow'] * np.sin(np.pi * i / long))
        values[y, left:right + 1] = 0
        start = left - west[i] + aside
        values[y, start:start + len(bark)] = bark


def barked(kapoks):
    values = np.asarray(kapoks.convert('RGBA')).copy()
    for name, trunk in TRUNKS.items():
        bowed(values, trunk, dice(f'fig-trunk-{name}'))

    return Image.fromarray(values, 'RGBA')
