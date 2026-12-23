"""The bed that the field's ground is laid on, as steps of its stone, water, leaf and root ramps: the small stones in its
gaps go in first and the water over what lies there last."""
import numpy as np

from bm_inks import ODD_STONE, WATERS
from bm_kit_matter import ramp
from bm_scene_field_heaps import heap
from bm_scene_field_tones import NEAR_LEAF, ROOT_BARK, picture

# the kit's own stone (`bm-rubble`), its face a little greyer, so that green is left to the moss
FALLEN = ramp('#16322b', '#23473a', '#345546', '#48664b', '#6b7a4f', '#959259', '#c6b769', '#ecd97f')
RAMPS = {
    'stone': FALLEN, 'ochre': np.asarray(ODD_STONE['field'], float), 'water': np.asarray(WATERS['water_moat'], float),
    'leaf': NEAR_LEAF, 'root': ROOT_BARK,
}
MATS = list(RAMPS)
CLEAR = -1


class Bed:
    """A stretch of the ground as steps of its ramps: `at` is its upper left corner in the zone, and all that is laid on
    it is written in the zone's own columns and rows."""

    def __init__(self, at, size):
        self.at, self.size = at, size
        self.tone, self.mat = np.zeros(size[::-1]), np.full(size[::-1], CLEAR)

    def grid(self):
        y, x = np.mgrid[0:self.size[1], 0:self.size[0]]

        return x + self.at[0], y + self.at[1]

    def put(self, where, tone, mat):
        self.tone = np.where(where, tone, self.tone)
        self.mat = np.where(where, MATS.index(mat), self.mat)

    def light(self, light, mat):
        """What another script drew as light from 0 to 1, NaN where it is not."""
        self.put(~np.isnan(light), np.nan_to_num(light) * (len(RAMPS[mat]) - 1), mat)

    def of(self, mat):
        return self.mat == MATS.index(mat)

    def shaded(self, front, deep):
        """What lies behind a stone and close to its right and its foot has none of the day."""
        for step in range(deep, 0, -1):
            cast = np.roll(front, (step, max(1, step - 1)), (0, 1)) | np.roll(front, (0, step), (0, 1))
            self.tone[cast & ~front] -= 0.7

    def picture(self):
        rgb = np.zeros((*self.tone.shape, 3))
        for number, ramp in enumerate(RAMPS.values()):
            mine = self.mat == number
            rgb[mine] = ramp[np.clip(self.tone[mine].round(), 0, len(ramp) - 1).astype(int)]

        return picture(rgb, self.mat != CLEAR)


def bedded(bed, tops, seed, dim=0.42):
    """Small stones deep in the gaps, under the line `tops` of (column, row): the great ones lie on them."""
    line = [(x - bed.at[0], row - bed.at[1]) for x, row in tops]
    light = heap(*bed.size, line, seed)
    bed.put(~np.isnan(light), np.nan_to_num(light) * 7 * dim, 'stone')


def drowned(bed, start, end, row):
    """Water up to `row` between two columns, over all that lies there already."""
    column, line = bed.grid()
    under = (column >= start) & (column < end) & (line >= row)
    seen = np.where(bed.mat == CLEAR, 1, bed.tone)
    bed.put(under, np.clip(1.2 + (seen - 2) * 0.34 - (line - row) / 12, 0, 2.4), 'water')

    return bed
