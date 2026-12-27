"""The last screen of the way down out of `gal-fall`: its far wall, and its near masonry, torn off at the right.

In the painting the band of light leans twice as much as over the hall and the landing. Its stones lie in clear courses, so each
course goes sideways as a whole until the band is one: `COURSES`. What a course leaves free at its end is filled with whole stones
of the plain wall."""
import numpy as np

from pk_hall_painted_fall_lay import JOINT, bare, lay, lifted, single, without_specks
from pk_hall_painted_fall_stones import KIND, KINDS, LIGHT, STONE, near_edge, scene
from pk_hall_painted_fall_upper import kinds_of
from pk_wall_painted_stones import closed_in, grown

WIDTH, FIRST, HEIGHT = 384, 468, 216
# the far wall lies so many rows lower than it is painted, so its last whole course ends on the hall's last row
LOWER = 9
# what the painted lightness becomes: the evening on the landing under it is copper and sand, and no lighter than that
PAINTED, SEEN = (0, 10, 16, 22, 28, 35, 45, 55, 65, 75, 85), (7, 13, 19.5, 27, 32, 36.5, 43.5, 50.5, 58, 66, 72)
# so many columns to the side, and which stones of the far wall: the numbers `scene` gives them
COURSES = (
    (-46, (24, 18, 25, 21, 13, 22, 23, 26, 14, 27, 15)),
    (-38, (30, 33, 34, 35, 28, 36, 40, 32, 38, 31, 41, 39)),
    (-30, (46, 42, 43, 49, 47, 50, 48, 54, 44, 51)),
    (-22, (52, 60, 58, 57, 55, 56, 67, 63, 59, 64, 62)),
    (-10, (71, 66, 65, 73, 70)),
    (4, (75, 76, 77, 78, 72, 74, 80, 81)),
    (0, (84, 82, 85, 86, 89, 90, 87)),
    (7, (96, 97, 92, 93, 95)),
    (13, (102, 99, 103, 98)),
)
# columns wider, rows higher, and so many columns more to the side
CHANGED = {102: (8, 0, -8)}
# whole stones of the plain wall: (number, kind, lightness, column, row, columns wider, rows higher)
FAR_FILLED = (
    (4, 'umber', 28, 288, 20), (67, 'brown', 27, 265, 35, 0, -2), (-6, 'brown', 28, 266, 46, -10, -3), (29, 'umber', 27, 245, 70),
    (31, 'brown', 27, 245, 90), (68, 'umber', 26, 213, 109), (11, 'umber', 27, 222, 121), (65, 'umber', 34, 141, 69, 1, -3),
    (67, 'umber', 33, 152, 121, 0, -1),
)
# the torn end of the near masonry, a pixel of each of its stones, stands so much further right, over the end of the vault, and
# these stones close the gap
TORN = ((320, 150), (333, 146), (364, 146), (344, 162), (305, 167), (315, 177), (281, 192), (274, 212))
FURTHER = 22
NEAR_FILLED = (
    (26, 'umber', 30, 315, 139, -2, -2), (-5, 'brown', 30, 279, 158, -8, -2), (18, 'umber', 30, 267, 185),
    (67, 'brown', 25, 267, 207, 0, -3),
)
# from this row on it is torn; its last rows are the joint over the vault
TEARS, LAST = 139, 214
UNDER_IT = np.s_[158:, 282:]
# half the widest joint between two stones that stand on each other there
JOINTED = 4
REACH = 8
# two wine stones of the near masonry stood side by side
UMBER = {30: 'umber'}
# its uppermost joints are as dark as those of the wall over it, the others as they are painted
JOINTS = ((18, 100), (0.72, 1))
# the stones of `gal-fall` have hardly a lit rim, so those put between them have no more than so much,
# and their joints are no darker than so much under them
RIMMED, DEEPER = 5, 10
# they are numbered from here on
OTHERS = 500


def seen(layer):
    out = layer.copy()
    out[..., LIGHT] = np.interp(layer[..., LIGHT], PAINTED, SEEN)

    return out


def filled(out, stones):
    for at, (number, kind, light, column, row, *longer) in enumerate(stones):
        piece = single(number, kind, light, *longer)
        piece[..., STONE] = np.sign(piece[..., STONE]) * (OTHERS + at)
        own = piece[..., STONE] > 0
        piece[own, LIGHT] = np.minimum(piece[own, LIGHT], light + RIMMED)
        piece[~own, LIGHT] = np.maximum(piece[~own, LIGHT], light - DEEPER)
        lay(out, piece, column, row)

    return out


def far():
    source, out = seen(scene(False)), bare(HEIGHT, WIDTH)
    filled(out, FAR_FILLED)
    for aside, names in COURSES:
        for name in names:
            rows, columns = np.nonzero(source[..., STONE] == name)
            wider, higher, more = CHANGED.get(name, (0, 0, 0))
            lay(out, lifted(source, name, wider, higher, REACH), columns.min() + aside + more, rows.min() + LOWER)

    out = without_specks(out)
    joint = out[..., STONE] <= 0
    out[..., LIGHT] *= np.where(joint, np.interp(np.arange(HEIGHT), *JOINTS)[:, None], 1)

    return of_the_dusk(out, 31)


def of_the_dusk(layer, seed, own=()):
    """Umber and brown like the wall over them, with a few that stay rust and wine. `own`: the kinds of some."""
    out = layer.copy()
    for name, kind in (kinds_of(layer, FIRST, seed) | dict(own)).items():
        out[np.abs(layer[..., STONE]) == name, KIND] = KINDS.index(kind)

    return out


def near():
    """The near masonry, where it is, and where it is torn off."""
    source = seen(scene(True))
    names, columns = source[..., STONE], np.arange(WIDTH)
    here = columns >= near_edge()[:, None]
    out = bare(HEIGHT, WIDTH)
    torn = [names[row, column] for column, row in TORN]
    stays = here & ~np.isin(np.abs(names), torn)
    out[stays] = source[stays]
    out[TEARS:][(names[TEARS:] > 0) & np.isin(names[TEARS:], clouds(names, torn))] = (JOINT, 0, 0)

    filled(out, NEAR_FILLED)
    for name in torn:
        rows, own = np.nonzero(names == name)
        lay(out, lifted(source, name), own.min() + FURTHER, rows.min())
    out[LAST:, :, STONE], out[LAST:, :, LIGHT] = 0, JOINT

    stands = standing(out[..., STONE] > 0) | (columns < UNDER_IT[1].start - FURTHER)

    return of_the_dusk(out, 32, UMBER), here & stands, here & ~stands


def standing(stone):
    """The torn stones with the joints between them, and a dark rim one pixel wide."""
    body = np.pad(stone, JOINTED, mode='edge')
    whole = grown(closed_in(~grown(~grown(body, JOINTED), JOINTED)), 1)[JOINTED:-JOINTED, JOINTED:-JOINTED]
    whole[:TEARS], whole[LAST:] = True, whole[LAST - 1]

    return whole


def clouds(names, torn):
    """What is taken for a stone under the tear is a cloud."""
    under = names[UNDER_IT]

    return [name for name in np.unique(under[under > 0]) if name not in torn]
