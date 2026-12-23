"""How near its flame each pixel of the passages is, 0 at the rim of a round and 1 at the flame, for every lamp and for
the niche's candles. It falls off evenly, as light does, and what it falls on breaks it: one stone lies a little farther
back than the next, and a round never has a straight side. Where two rounds meet, each pixel is the nearer one's alone.
"""
import numpy as np

from bm_kit_matter import noise
from bm_scene_pass_parts import LEFT, TALL, WIDE
from bm_scene_pass_road import LAMPS, ROAD, SLABS, SLAB_TOP, at, columns, floor_rows

# the lamps nobody guards, in the two cellars, and the niche: the middle between its two candles
LOW, NICHE = ((566, 166), (755, 183)), (756, 116)
# what burns in a room lights nothing outside it: from, to, its ceiling, and the row under its floor
ROOMS = {LOW[0]: (502, 581, 148, 200), LOW[1]: (700, 802, 151, 200), NICHE: (706, 804, 0, 151)}
# how far each lamp reaches, in the order of the road: one on every screen is the light one goes to, and those beside it
# are small, with the blue dark between them; the two on the first screen leave the day on its heap the brightest thing there
REACH, LOW_REACH, NICHE_REACH = (42, 50, 42, 64, 42, 54, 42), 42, 50
# and how near its flame the wall by it is at the most: a small one's heart stays ochre, so its bowl is seen before it
HEART = (0.7, 0.72, 0.7, 1, 0.7, 1, 0.7)
# behind whoever fights the wall is a dull tan, cooler and darker than any raider: so far up from the floor, and never
# more light than this but close round the flame
BODIES, HELD, CLOSE = (2, 42), 0.32, 6
# a flame that leaps is brighter at its heart, and its round no wider, or stones at the rim would blink
LEAPS_FROM, LEAPS = 0.42, 0.07
OVER_CELLAR = ROAD - SLAB_TOP
# how much of a stone's light is its middle's, and how far one is set back from the next
WHOLE, SET_BACK = 0.34, 0.045


def standing_rows():
    """The floor whoever fights stands on: the ground's, or the one left over a cellar."""
    floor, x = floor_rows(), columns()
    for first, last in SLABS:
        floor = np.where((x >= at(first)) & (x < at(last)), OVER_CELLAR, floor)

    return floor


def in_room(flame, x, y):
    left, right, top, foot = ROOMS.get(flame, (LEFT, LEFT + WIDE, 0, TALL))

    return (x >= left) & (x < right) & (y >= top) & (y < foot)


def near_to(flame, reach):
    """How near its flame each pixel is, by nothing but how far off it is."""
    y, x = np.mgrid[0:TALL, LEFT:LEFT + WIDE].astype(float)
    inside = in_room(flame, x, y)
    uneven = 0.07 * noise((WIDE, TALL), (19, 13), 31 + flame[0])
    if flame == NICHE:
        return over_candles(x - flame[0], y - flame[1], reach, uneven) * inside

    # a flame lights more of the wall over it than under the bowl it burns in
    up = np.where(y > flame[1], 1.14, 0.94)
    far = np.hypot(x - flame[0] + 0.5, (y - flame[1] + 2.5) * up) / reach

    return np.clip(1 - far + uneven, 0, 1) * inside


def over_candles(x, y, reach, uneven):
    """Two flames, one light: a dome over each of them that climbs the back of the niche, the left one the higher, and
    the hollow between the two filled by the stone lotus that throws it back."""
    each = [np.hypot((x + side * 24) * 1.1, (y - lift) * np.where(y > lift, 1.2, tall)) for side, lift, tall in ((1, -4, 0.7), (-1, 0, 0.82))]
    far = np.minimum(np.minimum(*each), np.hypot(x * 0.86, (y + 4) * 1.02) + 5) / reach

    return np.clip(1.02 - far + 1.3 * uneven, 0, 1)


def behind_bodies(share, flame):
    y, x = np.mgrid[0:TALL, LEFT:LEFT + WIDE].astype(float)
    up = (floor_rows() if flame in LOW else standing_rows())[None] - y
    there = np.clip(np.minimum(up - BODIES[0], BODIES[1] - up) / 9, 0, 1)
    close = np.clip((np.hypot(x - flame[0], y - flame[1] + 2) - CLOSE) / 9, 0, 1)

    return np.where(share > HELD, share - (share - HELD) * 0.8 * there * close, share)


class Reach:
    def __init__(self, beds):
        self.beds = beds
        self.back = np.random.default_rng(7).uniform(-SET_BACK, SET_BACK, beds.count)
        self.flames = [*zip(LAMPS, REACH), *((flame, LOW_REACH) for flame in LOW), (NICHE, NICHE_REACH)]
        near = np.stack([near_to(flame, reach) for flame, reach in self.flames])
        # in a room its own light comes first
        near += np.array([flame in ROOMS for flame, _ in self.flames])[:, None, None] * (near > 0)
        self.nearest = np.argmax(near, 0)

    def bare(self, place, turn=0, shrunk=1.0):
        """The share of one light, whether or not another is nearer."""
        flame, reach = self.flames[place]

        return leapt(near_to(flame, reach * shrunk), turn)

    def whose(self, names, count):
        """The one light each thing takes: two of them laid on it would turn it red."""
        shares = [np.bincount(names.ravel(), self.bare(place).ravel(), minlength=count) for place in range(len(self.flames))]

        return np.argmax(shares, 0)

    def of(self, place, turn=0, shrunk=1.0):
        """The share of one light, where it is the nearest: by its place among `flames`, `shrunk` as it burns down."""
        flame, _ = self.flames[place]
        share = self.on_stones(self.bare(place, turn, shrunk))
        share = share if flame == NICHE else behind_bodies(share, flame)
        share = np.minimum(share, HEART[place]) if place < len(LAMPS) else share
        y, x = np.mgrid[0:TALL, LEFT:LEFT + WIDE]

        return np.where((self.nearest == place) & in_room(flame, x, y), share.clip(0, 1), 0)

    def on_stones(self, share):
        """A stone is a little more even than the light on it, and one that is set back from its neighbours darker."""
        names, count = self.beds.names, self.beds.count
        size = np.maximum(np.bincount(names.ravel(), minlength=count), 1)
        middle = np.bincount(names.ravel(), share.ravel(), minlength=count) / size
        whole = (1 - WHOLE) * share + WHOLE * middle[names] + self.back[names] * np.clip(share * 6, 0, 1)

        return np.where(share > 0, np.where(names > 0, whole, share), 0)


def leapt(share, turn):
    return np.where(share > LEAPS_FROM, share + LEAPS * turn * (share - LEAPS_FROM) / (1 - LEAPS_FROM) * 2, share)
