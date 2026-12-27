"""The dust of the gate's roof that falls under him, painted by PixelLab (`pixellab/dust`), a pixel to a world pixel (the backdrop's
`wall`): `fall-dust`, the clouds a raider throws up, in the evening sun, and `gap-puff-0` to `-6`, what goes down with him through the
hole in the hall's foot, in the brown of its stones.

    ~/flux3-env/bin/python pk_pixellab_roof_dust.py
"""
import numpy as np

from pk_pixellab_crumbs import crumbling, pieces
from pk_pixellab_dust import DUST, FLAKES, burst, run
from pk_pixellab_strips import coloured, inks, packed, painted
from pk_sheet import OUT, picture_of
from pk_wall_painted_cut import flip, lay_on, solid
from pk_wall_painted_save import written

WALL = OUT / 'wall'
EVENING = inks('#8a5a3c', '#96663f', '#aa744a', '#b98656', '#c8986a', '#d8ac7c')
BROWN = inks('#70492c', '#7d5433', '#8b603b', '#9a6d45', '#aa7c50', '#bb8d5d')
# a cloud: its column and row, picture by picture what is painted, the picture it begins to sink at, and which
# way its flakes are broken. A shower of grains that runs out of the clouds as they thin: its column and row, whether it is turned over,
# the picture it begins at, and in how many it is seen
# where the gate's roof falls: one cloud low in the gap and one out of each end of it
FALL = {
    'size': (120, 176), 'frames': 8, 'tones': EVENING,
    'clouds': (
        (38, -20, ['burst-low', 'thins-0', 'thins-2'], 1, 3),
        (-14, -26, [*run('wall', 2, 3, 4), 'thins-0', 'thins-2'], 3, 8),
        (80, -18, ['burst-1', *run('road', 2, 3, 5, 6)], 4, 6),
    ),
    'showers': ((22, 2, False, 3, 5), (-30, 4, True, 5, 3)),
}
# through the hole he falls between two of them, off its left lip and off its right one
GAP = {
    'size': (150, 112), 'frames': 7, 'tones': BROWN,
    'clouds': (
        (-22, -24, ['thins-0', 'thins-2'], 0, 5),
        (32, -40, ['burst-low', 'road-5', 'road-6', 'thins-0', 'thins-2'], 2, 2),
    ),
    'showers': ((-30, 20, False, 1, 5), (24, 14, True, 4, 3)),
}
# with each picture since it began, how many rows lower a cloud is, and in how many pictures its flakes are gone; and how many rows lower
# the grains are than they were painted
SINKS, CRUMBLES = (0, 3, 8, 14, 21, 29, 38), 4
GRAINS_SINK = (0, 5, 11, 18, 26)
# a shower's first picture has a last clod of the stream it was painted out of: what is no grain is so large
CLOD = 7


def shower(number, tones):
    fine = np.zeros((96, 112, 4))
    for grain, column, row in pieces(coloured(painted(f'dust/shower-{number}'), DUST, tones)):
        if solid(grain).sum() < CLOD:
            lay_on(fine, grain, column, row)

    return fine


def rained(on, number, tones, which):
    column, row, turned, first, lasts = which
    since = number - first
    if 0 <= since < lasts:
        fine = shower(since, tones)
        lay_on(on, flip(fine) if turned else fine, column, row + GRAINS_SINK[since])


def clouded(on, number, tones, which):
    column, row, steps, sinks_at, seed = which
    crumbled = number - len(steps) + 1
    piece = burst(steps[number], tones) if crumbled <= 0 else crumbling(burst(FLAKES, tones), seed, crumbled, CRUMBLES)
    lay_on(on, piece, column, row + SINKS[max(0, number - sinks_at)])


def falling(place, number):
    on = np.zeros((*place['size'], 4))
    for which in place['showers']:
        rained(on, number, place['tones'], which)

    for which in place['clouds']:
        clouded(on, number, place['tones'], which)

    return on


if __name__ == '__main__':
    packed('fall-dust', [falling(FALL, number) for number in range(FALL['frames'])], WALL)
    for number in range(GAP['frames']):
        written(picture_of(falling(GAP, number)), WALL / f'gap-puff-{number}.png')
