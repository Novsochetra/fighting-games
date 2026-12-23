"""The Thorn Bearer's krama, wound round him as a kilt: drawn once, so it is as big in every pose he stands in, and only
its hem follows his legs. The painter's is there at two sizes, and it is the brightest thing on him."""
import numpy as np

from bm_raider_inks import CLEAR
from bm_raider_layers import moved, stacked, swapped
from bm_raider_thornman_cloth import CHECK, STAGE, checks_laid

# from the belt's middle, columns ahead and rows down: the hem from back to front, his feet apart, one passing the
# other, the whole of him sitting on the hind one, and bent far ahead
HEMS = dict(
    apart=((-13, 7), (-10, 9), (-4, 10.6), (3, 11.4), (8, 10.4), (11, 7.4)),
    passing=((-12, 9), (-8, 10.6), (-1, 11.4), (5, 11.4), (10, 9)),
    sitting=((-15, 6), (-11, 8), (-4, 10), (3, 12), (8, 11)),
    shoving=((-14, 7), (-9, 9.4), (-2, 11.4), (4, 11.4), (9, 9.4), (13, 7)),
)
# his belt, from back to front
BELT = -9, 7
# over his front thigh it turns from the light: from the first of these lines on, `(column at the belt, at the hem)`,
# with a crease in its shade and beyond that a fold whose edge is lit
SHADE = 1.5, 4
CREASE = 3, 6
RIDGE = 5, 9
# how many rows a check at either side stands over one in the middle, as they go round him
ROUND = 2


class Fall:
    """How each pixel lies to the cloth: how far down it, 0 at the belt and 1 at the hem, and how far from its edges."""

    def __init__(self, hem, along, row, sway):
        x, y = (np.floor(place).astype(int) for place in STAGE.spots())
        self.x, self.down, self.sway = x - along, row - y, sway
        self.low = np.interp(self.x - sway, *zip(*hem))
        self.share = np.clip(self.down / np.maximum(self.low, 1), 0, 1)
        back, front = hem[0], hem[-1]
        self.whole = (self.down >= 0) & (self.down <= self.low + 0.5)
        self.whole &= (self.x >= self.run(BELT[0], *back)) & (self.x <= self.run(BELT[1], *front))

    def run(self, top, foot, rows=None):
        """Where a line from the belt to the hem is in each row."""
        share = np.clip(self.down / rows, 0, 1) if rows else self.share

        return np.floor(top + (foot + self.sway - top) * share + 0.5)


def round_him(fall, along, belt):
    """The left top pixels of the checks: rows of them that rise to either side, each check set down whole."""
    for column in range(-6, 6):
        x = column * CHECK + round(fall.sway / 2)
        rise = round(ROUND * (x / 12) ** 2)
        for row in range(-1, 5):
            yield along + x, belt - row * CHECK - 1 + rise


def kilt(kind, along, belt, sway=0):
    """The kilt hung from the row `belt`, its sash over it, its hem `sway` pixels behind or ahead."""
    ink = STAGE.inks.at
    fall = Fall(HEMS[kind], along, belt, sway)
    shade = (fall.x >= fall.run(*SHADE)) | (fall.down == 0)
    layer = checks_laid(np.full(fall.x.shape, CLEAR), fall.whole, shade, round_him(fall, along, belt))

    for line, first, name in ((CREASE, 0.35, 'brown'), (RIDGE, 0.12, 'red')):
        layer = np.where(fall.whole & (fall.x == fall.run(*line)) & (fall.share > first), ink[name], layer)

    return np.where(sash(fall), np.where((fall.down == -3) & (fall.x < 3), ink['red'], ink['red_shade']), layer)


def sash(fall):
    """The two turns of it round his waist, over the kilt."""
    return np.isin(fall.down, (-3, -2)) & (fall.x >= BELT[0]) & (fall.x <= BELT[1] - 1)


def wearing(legs, chest, cloth):
    """Legs, chest and kilt put together, no light on his thighs right under the hem."""
    solid = np.where(cloth != CLEAR, 1, 0)
    under = sum(moved(solid, 0, -down) == 1 for down in (1, 2, 3)) > 0

    return stacked(swapped(legs, STAGE.inks, dict(breech_light='breech'), under), (chest, False), cloth)
