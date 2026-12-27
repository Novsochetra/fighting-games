"""The high wall of the fall, from the courses that are seen through the broken floor down to the last screen of the way: the plain
wall `wall-face-2` as it is painted, twice one under the other, the second time so many columns aside, so that no screen shows a
stone twice. Red and wine stones above, umber and brown ones below, and the band of light on them."""
from functools import cache

import numpy as np

from pk_hall_painted_fall_door import with_the_door
from pk_hall_painted_fall_lay import JOINT, bare, dusk, lay, lifted
from pk_hall_painted_fall_light import in_the_light
from pk_hall_painted_fall_plain import ROUND_AGAIN, plain
from pk_hall_painted_fall_stones import KINDS, LIGHT, STONE
from pk_wall_painted_stones import grown

WIDTH = 384
# the first course under the stones of the broken floor, and the row under the last one
TOP, PAST = 62, 487
# a joint of the plain wall that goes from one side to the other is on this row, and the two walls begin under it: which columns
# of it each one begins with. In the second so many rows are left out, inside the stones of two of its courses
BEGINS, ASIDE = 60, (0, 168)
LEFT_OUT = ((74, 4), (147, 4))
HIGH = ROUND_AGAIN[0]
# stones a plant has eaten into in the painting, or that are lost in the dark, and which other one stands there: (that one, columns
# wider, rows higher, its first column, its first row)
INSTEAD = {19: (-55, -2, -3, 288, 61), 23: (72, -4, -1, 50, 63), 54: (11, 2, 5, 172, 139), 62: (5, -9, -2, 214, 168), 56: None,
           7: (-50, -15, 5, 252, 15)}
# one stone with a crack is enough: the second wall has another in its place
IN_THE_SECOND = {41: (-6, 8, 2, 57, 108)}
# half shade: how light a stone is on these rows
SHADE = ((62, 160, 300, 470), (21, 27.5, 30, 31))
# the joints are as dark as those of the wall over it, and further down as they are painted
JOINTS = ((62, 130), (0.62, 1))
# how many of the wine stones and of the rust ones stay what they are on these rows; the others are umber or brown
STAY = {'wine': ((66, 170, 260, 470, 500), (1, 0.75, 0.2, 0.08, 0.35)), 'rust': ((66, 170, 260, 487), (0.8, 0.6, 0.3, 0.2))}

# one stone in so many is a rare one whatever is painted, wine above and grey below; over this row one that may be neither is rust
RARE, WINE, REDDER = 0.16, ((170, 420), (0.9, 0.25)), 200


def rows_of(copy):
    """The rows of the plain wall that this one of the two has, from its first course down."""
    rows = np.arange(BEGINS, BEGINS + HIGH)
    if copy:
        gone = np.concatenate([np.arange(first, first + many) for first, many in LEFT_OUT])
        rows = rows[~np.isin(rows, gone)]

    return rows % HIGH


@cache
def healed(copy=0):
    """The plain wall with those stones in the place of the others."""
    out = plain().copy()
    for name, other in (INSTEAD | (IN_THE_SECOND if copy else {})).items():
        gone = np.abs(out[..., STONE]) == name
        out[gone & (out[..., STONE] > 0), LIGHT] = JOINT
        out[gone, STONE] = -name
        if other:
            piece = lifted(plain(), abs(other[0]), *other[1:3])
            piece[..., STONE] = np.sign(piece[..., STONE]) * name
            lay(out, piece[:, ::-1] if other[0] < 0 else piece, *other[3:])

    return out


def once(copy):
    columns = (np.arange(WIDTH) + ASIDE[copy]) % ROUND_AGAIN[1]
    out = healed(copy)[np.ix_(rows_of(copy), columns)]
    out[..., STONE] += np.sign(out[..., STONE]) * 100 * copy
    # its first and last rows are the joint
    out[[0, -1], :, STONE] = -np.abs(out[[0, -1], :, STONE])

    return out


def beside(names, own):
    """The stones round one."""
    near = names[grown(own, 4)]

    return set(np.unique(near[near > 0]).astype(int))


def kinds_of(layer, first, seed=23):
    """What each stone is: like the painted one above, more and more umber and brown further down, and no two wine or grey ones
    side by side."""
    rng, names, out = np.random.default_rng(seed), layer[..., STONE], {}
    for name in np.unique(names[names > 0]).astype(int):
        own = names == name
        row = first + np.nonzero(own)[0].mean()
        kind = KINDS[int(np.median(layer[own, 1]))]
        near = {out.get(one) for one in beside(names, own)}
        if rng.random() > np.interp(row, *STAY.get(kind, ((0,), (0.5,)))):
            kind = 'brown' if rng.random() < 0.45 else 'umber'
        rare = 'wine' if rng.random() < np.interp(row, *WINE) else 'grey'
        if rng.random() < RARE:
            kind = rare
        if kind in near and kind in ('wine', 'grey'):
            kind = 'rust' if row < REDDER else 'umber'
        out[name] = 'brown' if kind == 'sand' else kind

    return out


def upper():
    """Rows `TOP` to `PAST` of the hall."""
    walls = np.concatenate([once(0), once(1)])[:PAST - TOP]
    out = bare(PAST - TOP, WIDTH)
    out[:len(walls)] = walls
    rows = np.arange(TOP, PAST)
    shaded = dusk(out, 1, kinds_of(out, TOP))
    own = shaded[..., STONE] > 0
    shaded[own, 0] *= np.broadcast_to(np.interp(rows, *SHADE)[:, None], own.shape)[own]
    shaded[~own, 0] *= np.broadcast_to(np.interp(rows, *JOINTS)[:, None], own.shape)[~own]

    return in_the_light(with_the_door(shaded, TOP), TOP)
