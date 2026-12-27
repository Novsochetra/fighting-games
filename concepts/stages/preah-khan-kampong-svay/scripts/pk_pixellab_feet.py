"""The dust under feet, painted by PixelLab (`pixellab/feet`), a pixel to a world pixel (`assets/sprites/fx`). `pkLeapPuff`: somebody comes
down on his feet; `pkFallPuff`: a body is thrown down; `pkHeelPuff` and its twin to the left: behind the heel of one who runs; the same in
the brown of the galleries with `Stone` in the name. It is at its highest as the foot strikes, runs out and falls to grains. Hooves, wheels
and what runs over an edge: `pk_dust_painted.py`.

    ~/flux3-env/bin/python pk_pixellab_feet.py
"""
import numpy as np

from pk_pixellab_dust import DUST, run
from pk_pixellab_strips import coloured, inks, packed, painted
from pk_wall_painted_cut import flip, solid

# its six painted browns over the sand and over the stones of the galleries
GROUNDS = {
    '': inks('#9e7446', '#ab8150', '#b98d5a', '#c49b63', '#cda76c', '#e6ca95'),
    'Stone': inks('#6a4c35', '#72523a', '#7f5d42', '#8a6444', '#936a47', '#be8f59'),
}
# which pictures, left, top, right, bottom of the canvas (the ground is its row 25), and the one where it lies there as crumbs
LANDS = run('lands', 1, 2, 3, 4, 5, 7), (0, 14, 64, 26), 'lands-5'
FALLS = run('falls', *range(6)), (2, 10, 94, 26), 'falls-4'
# a heel throws up less than a landing: the left of its two bits once it has sunk, up to this column
HEELS, LEFT_BIT = (run('lands', 3, 4, 5, 6, 7), (0, 16, 36, 26), 'lands-5'), 31
# it was painted on a level line: where more pixels than so many lie side by side on the ground, the gaps between the crumbs open it
LEVEL = 9


def torn_foot(frame, lying):
    foot = solid(frame)[-1]
    number = np.cumsum(~foot)
    is_level = foot & (np.bincount(number[foot], minlength=number[-1] + 1)[number] > LEVEL)
    frame[-1, is_level & ~solid(lying)[-1]] = 0

    return frame


def dust(which, ground):
    names, box, lying = which

    return [torn_foot(coloured(painted(f'feet/{name}', box), DUST, ground), painted(f'feet/{lying}', box)) for name in names]


def behind_the_heel(ground):
    frames = dust(HEELS, ground)
    for frame in frames:
        frame[:, LEFT_BIT:] = 0

    return frames


if __name__ == '__main__':
    for name, ground in GROUNDS.items():
        heels = behind_the_heel(ground)
        packed(f'pkLeapPuff{name}', dust(LANDS, ground))
        packed(f'pkFallPuff{name}', dust(FALLS, ground))
        packed(f'pkHeelPuff{name}', heels)
        packed(f'pkHeelPuff{name}Left', [flip(one) for one in heels])
