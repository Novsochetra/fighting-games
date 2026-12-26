"""The whole road of the Naga Causeway, out of ChatGPT's pictures, on the floors of
24-beng-mealea-causeway-stones.js: the zone's one road picture (`dress/moat-road.png`), and the decks that
stand before it."""
import numpy as np
from scipy import ndimage

import bm_new_bank
import bm_new_camp
import bm_new_gate
from bm_new_grade import graded, like_screen
from bm_new_join import joined
from bm_new_sheet import pieces, saved

GAME = 'apps/web/games/steel-and-dust-2/assets/backdrops/beng-mealea'
LEFT, WIDTH, HEIGHT = -300, 1464, 216
FLOOR = 184
# the feet of the columns begin here, with the water between them
FEET = 193


class Road:
    def __init__(self):
        self.values = np.zeros((HEIGHT, WIDTH, 4), int)

    def lay(self, part, x, y):
        left = x - LEFT
        part = part[: HEIGHT - y, : WIDTH - left]
        spot = self.values[y : y + part.shape[0], left : left + part.shape[1]]
        solid = part[..., 3] > 0
        spot[solid] = part[solid]


def blocks():
    sheet = [part for _, _, part in pieces('stones-c')]
    grade = like_screen(sheet[1][12:36, 4:124], (4, 100), (160, 184))
    _, broken, other, _, _, sunken = [graded(part, grade) for part in sheet]
    body = lambda part: part[11:]

    return {
        'west': joined(body(broken), body(other), 112),
        'east': eastern(broken),
        'sunken': sunken,
        'step': broken[:12, 131:147],
        'step-2': broken[:12, 147:163],
    }


def eastern(broken):
    # its raised end is two columns of ours wide, as on the sheet, but one step of ours is only 8 rows
    raised = np.delete(broken[:11], [5, 6, 7], axis=0)

    return joined(*[np.concatenate([raised, broken[11:]])] * 2, 96)


def closed(values):
    # where two lengths meet, the dark under the slabs goes on across the joint
    above = values[:FEET]
    solid = above[..., 3] > 0
    joint = ndimage.binary_closing(np.pad(solid, ((0, 0), (8, 8))), np.ones((1, 7)))[:, 8:-8] & ~solid
    under = np.cumsum(solid, axis=0) > 0
    nearest = ndimage.distance_transform_edt(~solid, sampling=(9, 1), return_indices=True)[1]
    gap = joint & under
    above[gap] = above[tuple(axis[gap] for axis in nearest)]


def first_length(road):
    # from the stair up off the bank to the breach
    parts = blocks()
    row = lambda rise: FLOOR - rise - 1
    road.lay(parts['sunken'][:, :60], 4, row(8))
    road.lay(parts['step'], 20, row(16))
    road.lay(parts['sunken'], 147, row(8))
    road.lay(parts['step'], 148, row(16))
    road.lay(parts['step-2'], 228, row(16))
    road.lay(parts['west'], 36, row(24))
    road.lay(parts['east'], 244, row(32))
    closed(road.values[:, -8 - LEFT : 341 - LEFT])


def main():
    road = Road()
    bm_new_bank.lay(road)
    first_length(road)
    bm_new_gate.lay(road)
    bm_new_camp.lay(road)

    saved(road.values, f'{GAME}/dress/moat-road.png')
    for name, deck in bm_new_gate.cut()[1].items():
        saved(deck, f'{GAME}/decks/moat-{name}.png')

    saved(bm_new_camp.crown(), f'{GAME}/decks/moat-crown.png')
    saved(bm_new_camp.mooring(), f'{GAME}/decks/moat-mooring.png')


if __name__ == '__main__':
    main()
