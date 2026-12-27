"""The dust devils, drawn by PixelLab for every step of their turn (`pixellab/devil`, `devil-far`, `devil-slender`, `devil-skirt`), so that
their bands travel round the column: the one of the dry lake (`bedDevil`), the dust it drags before those it passes (`bedDevilNear`), the two
pillars of Krut's gale (`krutDustDevil`, the same broad one in the tones of his storm, and `krutDustDevilB`, the slender one), and the one
far off on the plain (`fx/devil-lake-*`), painted at its own small size.
Each strip winds itself up first, then has one full turn, then goes: at its full height its uppermost band tears into grains that
fall, then the broad ones sink into their own dust, and that settles (`pixellab/bed-fall`).

    ~/flux3-env/bin/python pk_pixellab_devil.py
"""
import numpy as np

from pk_pixellab_strips import DUST, coloured, inks, laid, packed, painted, without_specks
from pk_sheet import OUT, picture_of
from pk_wall_painted_save import written

# a frame of the game's strips on each raw canvas, the foot of the funnel on its line
FRAME, COURT = (-8, -13, 72, 115), (-7, -13, 73, 115)
SETTLED = (8, -80, 88, 48)
RISES, TURNS, SINKS = ([f'devil/{part}-{i}' for i in range(count)] for part, count in (('rise', 8), ('turn', 8), ('sink', 4)))
# the dust it falls into, one before each frame that sinks, and what is left of it
CLOUDS = [f'bed-fall/{name}' for name in ('up-0', 'up-2', 'up-4', 'down-4')]
WISPS = [f'bed-fall/down-{i}' for i in (9, 11)]
# Krut's two rise and go in fewer ticks
QUICK_RISES = [RISES[i] for i in (0, 2, 3, 5, 6, 7)]
TEARS = ['devil/tear-0', 'devil/tear-1']
# the slender one goes down as it came up. The highest pictures of its rise were painted a quarter wider than it turns, so it comes
# up into the last two of its turn, the first of them lower: so many rows of its column are left out, down from this one
SLENDER_TURNS = [f'devil-slender/turn-{i}' for i in range(8)]
SLENDER = [[f'devil-slender/rise-{i}' for i in (0, 2, 3, 4)] + SLENDER_TURNS[6:], SLENDER_TURNS]
SLENDER += [['devil-slender/tear-1'], [f'devil-slender/rise-{i}' for i in (4, 3, 2)]]
LOWER, LEFT_OUT, FROM_ROW = 4, 8, 99
RAW = inks('#b68251', '#ca9961', '#d8ab73', '#e8bd82', '#e5c692', '#f0d19d', '#f7ddae', '#f8e1b5', '#f9e3b9')
# what lies between the bands was painted as dark as wood: dust before a bright sky is hardly darker than what the sun lies on
LAKE = inks('#dbb07a', '#dfb57f', '#e4bc86', '#ebc68e', '#eccb94', '#f3d8a6', '#f7ddae', '#f8e1b5', '#f9e3b9')
STORM = inks('#cb9464', '#d89e6e', '#e3ad7a', '#eebc88', '#f2c690', '#fad5a4', '#fad5a4', '#fde5bb', '#fde5bb')
LAKE_WISPS = LAKE[[0, 1, 2, 3, 5, 7]]
STORM_WISPS = STORM[[0, 1, 2, 3, 5, 7]]
SLENDER_RAW = inks('#a06c48', '#bd855b', '#d89e6e', '#eebc88', '#fad5a4', '#fde5bb')
PILLAR = inks('#b98358', '#c28b5d', '#cb9464', '#dca675', '#eebc88', '#fad5a4')
# what is left on the court's floor goes over into the floor's own brown before it is gone
ON_THE_COURT = ((WISPS[0], STORM[[0, 0, 1, 1, 2, 3]]), (WISPS[1], PILLAR[[0, 0, 0, 1, 2, 3]]))
PLAIN = inks('#a4724a', '#b98755', '#ca9862', '#d9a86e', '#d8b07c', '#f0d19d', '#f7ddae', '#f9e3b9')
FAR_STEPS = [f'rise-{i}' for i in range(4)] + [f'turn-{i}' for i in range(8)] + [f'rise-{i}' for i in (3, 2, 1, 0)]
# the dust of the skirt keeps the tones it was painted in, and is no higher than a knee
SAND = RAW
SKIRT, SWEEPS = (8, 17, 96, 31), 8
# a curl of the brim that has torn off hangs in the air as a wire
SPECK, LOOSE = 4, 120
# but not the grains a band tears into
GRAIN = 1
# and so does the whole brim as it begins to fall: what is above this row of the raw picture is cut off
CUT_ABOVE = {'devil/sink-0': 36}


def step(name, box, inks_of, becomes=None, least=SPECK):
    piece = painted(name, box)
    piece[:max(0, CUT_ABOVE.get(name, box[1]) - box[1])] = 0

    return coloured(without_specks(piece, least), inks_of, becomes)


def lower(piece):
    out = np.zeros_like(piece)
    out[LEFT_OUT:FROM_ROW + LEFT_OUT] = piece[:FROM_ROW]
    out[FROM_ROW + LEFT_OUT:] = piece[FROM_ROW + LEFT_OUT:]

    return out


def on_the_court(paints, parts):
    return life(COURT, paints, parts, []) + [step(name, SETTLED, DUST, tones) for name, tones in ON_THE_COURT]


def slender():
    frames = on_the_court((SLENDER_RAW, PILLAR, STORM_WISPS), SLENDER)
    frames[LOWER] = lower(frames[LOWER])

    return frames


def life(box, paints, parts, wisps):
    """`paints`: the colours a devil was painted in, what they become, and those of its dust; `parts`: its rise, its turn, its uppermost
    band as it tears, and its fall."""
    inks_of, tones, dust = paints
    rises, turns, tears, sinks = parts
    stands = [step(name, box, inks_of, tones) for name in (*rises, *turns)]
    torn = [step(name, box, inks_of, tones, GRAIN) for name in tears]
    clouds = [step(name, SETTLED, DUST, dust) for name in (*CLOUDS[:len(sinks)], *wisps)]
    falls = [laid(step(name, box, inks_of, tones, LOOSE), cloud) for name, cloud in zip(sinks, clouds)]

    return stands + torn + falls + clouds[len(sinks):]


if __name__ == '__main__':
    packed('bedDevil', life(FRAME, (RAW, LAKE, LAKE_WISPS), (RISES, TURNS, TEARS, SINKS), WISPS))
    packed('krutDustDevil', on_the_court((RAW, STORM, STORM_WISPS), (QUICK_RISES, TURNS, TEARS[:1], SINKS[:3])))
    packed('krutDustDevilB', slender())
    packed('bedDevilNear', [coloured(painted(f'devil-skirt/sweep-{i}', SKIRT), SAND) for i in range(SWEEPS)])
    for number, name in enumerate(FAR_STEPS):
        written(picture_of(coloured(painted(f'devil-far/{name}'), PLAIN)), OUT / 'fx' / f'devil-lake-{number}.png')
