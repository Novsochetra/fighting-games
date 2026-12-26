"""The False Naga's whole sheet: `~/flux3-env/bin/python np_false_naga.py`, then
`~/flux3-env/bin/python tools/pack_enemy_sheets.py falseNaga` from the repo's root.

Writes assets/sprites/enemies/falseNaga.png, a row a strip in the order of STRIPS, right-facing, FINE pixels
to a pixel of the 384 by 216 screen, as fine as the hero is drawn, every frame a figure ChatGPT painted whole. The
middle of its coil is FEET[0] of a frame, and the row FEET[1], the top of the coil, lies UNDER pixels over the coil's foot.
`NP_LOOK=<folder>` also writes contact sheets.
"""
import os
from functools import cache
from pathlib import Path

import numpy as np

from np_art import GAME, sheet
from np_false_naga_colours import in_colours, indexed, without_strays
from np_false_naga_cut import LIGHT, figures, kinds_of, opened, read, start_of
from np_false_naga_held import HELD, RUST, RUSTED
from np_false_naga_strips import PAINTED, STRIPS

FINE = 2
FRAME = (280 * FINE, 250 * FINE)
FEET = (180 * FINE, 130 * FINE)
UNDER = 22 * FINE
OUT = GAME / 'sprites/enemies/falseNaga.png'


@cache
def palette():
    return np.array(HELD + RUST)


@cache
def painting(name):
    """Which colour each pixel of a painting is, and its figures."""
    rgb, solid = opened(name)
    colours = palette() if name.startswith(RUSTED) else np.array(HELD)

    return in_colours(rgb, solid, colours), figures(solid, PAINTED[name].rows)


@cache
def frame(pose):
    """Which of its colours each pixel of a frame is, from 1, and 0 where it is clear."""
    index, found = painting(pose.painting)
    (left, top, right, bottom), mine = found[pose.figure]
    painted = PAINTED[pose.painting]
    cell = painted.cell / FINE
    middle, foot = painted.places[pose.figure]
    across, down = painted.starts[pose.figure]
    corner = start_of(middle + across - left, foot + down - top, cell)

    shown = np.where(mine, index, 0)[top:min(bottom, painted.sunk), left:right]
    shown[:, :max(0, painted.drowned - left)] = 0
    colours = palette()
    small = read(shown, colours, cell, corner)
    small = without_strays(small, colours, kinds_of(colours) == LIGHT)

    # the first cell right of the middle, and the last one over the foot
    first = round((middle + across - left - corner[0]) / cell)
    last = round((foot + down - top - corner[1]) / cell) - 1

    return framed(small, FEET[0] - first, FEET[1] + UNDER - pose.lifted * FINE - last, pose)


def framed(small, left, top, pose):
    rows, columns = np.nonzero(small)
    x, y = columns + left, rows + top
    if min(x.min(), y.min()) < 1 or x.max() > FRAME[0] - 2 or y.max() > FRAME[1] - 2:
        raise ValueError(f'{pose} does not fit its frame: {x.min(), y.min(), x.max(), y.max()}')

    out = np.zeros(FRAME[::-1], np.uint8)
    out[y, x] = small[rows, columns]

    return out


def contact_sheets(folder):
    for name, strip in STRIPS.items():
        frames = [indexed(frame(pose), palette()).convert('RGBA') for pose in strip]
        sheet(frames, Path(folder) / f'sheet-{name}.png', 3, 3, (96, 140, 140))


def main():
    rows = [np.hstack([frame(pose) for pose in strip]) for strip in STRIPS.values()]
    across = max(row.shape[1] for row in rows)
    whole = np.vstack([np.pad(row, ((0, 0), (0, across - row.shape[1]))) for row in rows])
    indexed(whole, palette()).save(OUT, transparency=0)
    print(', '.join(f'{name} {len(strip)}' for name, strip in STRIPS.items()))

    if os.environ.get('NP_LOOK'):
        contact_sheets(os.environ['NP_LOOK'])


if __name__ == '__main__':
    main()
