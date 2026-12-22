"""Where a flame reaches the gravel of the Laterite Cut's tops, it is orange again: the kit's own tops in
their lamplit ramp, laid over the soaked ones round each lamp, their light broken stone by stone at its
end. Columns are offsets in the zone, rows rows of the screen."""
import numpy as np

import pd_kit_cut
from pd_fx_tools import wavy
from pd_hill_kit import picture_of
from pd_kit_atlas import CELL, atlas
from pd_kits import in_ramps
from pd_zone_cut_ground import ZONE_LEFT, surface

TOP, FOOT, WIDTH = 96, 160, 1152
# how strong each flame's light lies on the gravel, column by column: the candle on the bank, the lean-to's
# lamp, the smith's fire, never whole, a stride round it, less for two more and gone by the hollow's sides,
# and the yard's candle, high over it
FLAMES = [[(0, 0.35), (22, 1), (52, 1), (78, 0)], [(662, 0), (674, 0.5), (694, 0.5), (706, 0)],
          [(804, 0), (813, 0.34), (822, 0.34), (829, 0.68), (862, 0.68), (869, 0.34), (879, 0.34), (889, 0)], [(1053, 0), (1063, 0.34), (1079, 0.34), (1089, 0)]]
# the ground each of them stands on or over: no light on the next bench over their heads
REACHES = [(0, 78), (656, 712), (790, 926), (1024, 1076)]
STEPS = (0.0, 0.34, 0.68, 1.0)


def lamplit_atlas():
    """The kit with its tops as a lamp shows them, clear where that is no other than the soaked kit."""
    plain, warm = (np.asarray(in_ramps(atlas(pd_kit_cut.kit(lamplit=each)), pd_kit_cut)).astype(float) for each in (False, True))
    same = np.abs(plain - warm).sum(-1) == 0
    warm[same] = 0

    return warm


def column_of(sheet, x):
    """The gravel over one column, 16 rows over the walk line and 16 under it, from the run or, at a
    drop, from the corner's own cell."""
    block, inside = x // CELL, x % CELL
    here = surface(block)
    if inside < 8 and surface(block - 1) - here >= CELL:
        source = inside
    elif inside >= 8 and surface(block + 1) - here >= CELL:
        source = 5 * CELL + inside
    else:
        source = (ZONE_LEFT + x) % (4 * CELL) + CELL

    return sheet[0:2 * CELL, source]


def light_at(x, flame, grain):
    """How much of the light a column takes, in four steps, their ends broken stone by stone."""
    share = np.interp(x + grain[x] * 4, [column for column, _ in flame], [strength for _, strength in flame])

    return STEPS[int(np.clip(round(share * 3), 0, 3))]


def lit_tops():
    """`cut-lit-tops`: all of them in one picture as wide as the zone."""
    sheet = lamplit_atlas()
    pixels = np.zeros((FOOT - TOP, WIDTH, 4))
    grain = np.repeat(wavy((8, WIDTH // 3 + 1), 2, 8, 12)[0], 3)[:WIDTH]
    for flame, (left, right) in zip(FLAMES, REACHES):
        for x in range(left, right):
            strip = column_of(sheet, x).copy()
            strip[:, 3] *= light_at(x, flame, grain)
            top = surface(x // CELL) - CELL - TOP
            for down in range(len(strip)):
                if 0 <= top + down < pixels.shape[0]:
                    pixels[top + down, x] = strip[down]

    return {'cut-lit-tops': picture_of(pixels)}
