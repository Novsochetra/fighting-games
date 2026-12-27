"""The light in the hall of the fall: one band that comes down from the upper right, from the broken roof to the landing's floor,
and the colours all its stones have in it and beside it. A stone's colour is its painted lightness on the ramp of its kind; in the
band it goes over into the copper and sand of the evening."""
import numpy as np

from pk_hall_painted_fall_stones import KIND, KINDS, LIGHT, STONE, lightness
from pk_hall_painted_roof_stones import DUSK
from pk_wall_painted_stones import moved

# the band's middle on row 0 and how far it leans on every row; half its width on these rows
MIDDLE, LEANS = 330, 0.34
HALF = ((61, 290, 468, 683), (60, 44, 36, 26))
# what the evening does to a stone in it, and to the uppermost, which stand in the light of the wall over them
POUR = ('462c1c', '70482a', '98663a', 'be864e', 'dea666', 'f6c888')
UPPER, UPPER_ENDS = ((56, 41, 28), (105, 73, 43), (155, 113, 64), (201, 153, 87), (232, 194, 132), (250, 228, 178)), (75, 190)
# dark to light, below the ramps: the deepest hole, a joint, its rim; and the joints of the wall over it
DEEP = ((26, 16, 12), (43, 31, 26), (52, 36, 28))
DEEP_ABOVE, ABOVE_ENDS = ((20, 18, 15), (25, 22, 18), (34, 29, 23)), (64, 150)
# from this lightness on a stone's own colour goes over into the evening's, and is all of it at the other
OWN, LIT = 33, 45
# a face has a few flat tones: so many steps of lightness are one
TONE = 1.6
# how light the light is in each of its steps, and the share of its half width from its middle that each one ends at
STEPS, ENDS = (60, 50, 38), (0.42, 0.78, 1.06)
# how much sooner or later one stone takes the light than the next, how much its own marks move that, how much more of it one has
SOONER, MARKS, MORE = 0.22, 0.012, 0.12
# across one stone the edge of the light leans as it does in the painting
ACROSS = 0.66


def rgb(colours):
    return np.array([[int(one[i:i + 2], 16) for i in (0, 2, 4)] if isinstance(one, str) else one for one in colours], float)


def middle_of(row):
    return MIDDLE - LEANS * np.asarray(row, float)


def half_of(row):
    return np.interp(row, *HALF)


def on_ramp(light, *ramps):
    """The colour of each lightness on the ramps, one after the other."""
    colours = np.concatenate([rgb(ramp) for ramp in ramps])
    order = np.argsort(lightness(colours))

    return np.stack([np.interp(light, lightness(colours)[order], colours[order, channel]) for channel in range(3)], -1)


def share(rows, ends):
    return np.clip((np.asarray(rows, float) - ends[0]) / (ends[1] - ends[0]), 0, 1)[..., None]


def coloured(layer, first=0):
    """`first`: the row of the hall this layer's own first one is."""
    light = np.round(layer[..., LIGHT] / TONE) * TONE
    rows = np.broadcast_to(np.arange(len(light))[:, None] + first, light.shape)
    deep = on_ramp(light, DEEP_ABOVE, POUR[1:]) * (1 - share(rows, ABOVE_ENDS))
    deep += on_ramp(light, DEEP, POUR[1:]) * share(rows, ABOVE_ENDS)

    own = np.zeros((*light.shape, 3))
    for number, kind in enumerate(KINDS):
        there = layer[..., KIND] == number
        own[there] = on_ramp(light[there], DEEP[:1], DUSK[kind])
    evening = on_ramp(light, DEEP[:1], UPPER) * (1 - share(rows, UPPER_ENDS))
    evening += on_ramp(light, DEEP[:1], POUR) * share(rows, UPPER_ENDS)
    lit = share(light, (OWN, LIT))
    stone = own * (1 - lit) + evening * lit

    return np.dstack([np.where((layer[..., STONE] > 0)[..., None], stone, deep), np.full(light.shape, 255.0)])


def chance(names, seed):
    """A number from -1 to 1 for every stone, the same one each time."""
    numbers = np.random.default_rng(seed).uniform(-1, 1, int(np.abs(names).max()) + 1)

    return numbers[np.abs(names).astype(int)]


def centres(names):
    """The row of the middle of the stone each pixel belongs to."""
    names = np.abs(names).astype(int)
    count = np.maximum(np.bincount(names.ravel()), 1)
    rows = np.broadcast_to(np.arange(len(names))[:, None], names.shape)

    return (np.bincount(names.ravel(), rows.ravel()) / count)[names]


def in_the_light(layer, first=0, seed=5):
    """The stones of a wall as the band falls on it: each takes it a little sooner or later, in steps across its face."""
    out, names, light = layer.copy(), layer[..., STONE], layer[..., LIGHT]
    rows, columns = np.arange(len(light))[:, None], np.arange(light.shape[1])[None]
    middle = centres(names)
    away = np.abs(columns - middle_of(middle + first) + (rows - middle) * ACROSS) / half_of(middle + first)
    soft = sum(moved(light, step) for step in ((0, 0), (0, 1), (1, 0), (1, 1))) / 4
    own = np.median(light[names > 0])
    away += chance(names, seed) * SOONER - (soft - own) * MARKS * (names > 0)

    more = 1 + chance(names, seed + 1) * MORE
    for step, end in reversed(list(zip(STEPS, ENDS))):
        inside = away < end
        lit = np.where(names > 0, light * step * more / own, light * (0.6 + step / 40))
        out[inside, LIGHT] = np.minimum(lit, 74)[inside]

    return out
