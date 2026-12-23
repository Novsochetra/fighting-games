"""The low stone a dead tree has taken hold of, between the heads of the old road, and the tree the egrets
roost in. The row a fighter stands on is `WALK`."""
import numpy as np

from bm_inks import OUTLINE, SUN
from bm_kit_matter import noise
from bm_props_lines import grow
from bm_props_matter import blank, outlined, painted
from bm_scene_crossing_drowned import drowned
from bm_scene_crossing_moss import cushions
from bm_scene_crossing_old_road import ROOM, UNDER, WALK, WATER, lined, wetted
from bm_scene_crossing_parts import clear, lay, parts_of, picture, sunlit
from bm_scene_crossing_pillars import Stones, worn
from bm_scene_crossing_sunk import ashlar
from bm_scene_crossing_things import dead_tree

# how high the tree's stone stands, how long it is, and the roots over it: a thin one that ends on the stones, a thick
# one that winds down into the water, two short ones over the paving's right end, so no two of them make a frame
HELD, WIDE = 16, 34
GRIP = (
    (((24, WALK - 3), (15, WALK + 2), (10, WALK + 9), (11, WALK + 19)), (4, 1)),
    (((28, WALK - 3), (35, WALK + 2), (37, WALK + 8), (35, WALK + 15)), (3, 1)),
    (((25, WALK - 3), (28, WALK + 7), (22, WALK + 17), (26, WALK + 28), (24, WALK + 44)), (6, 4)),
    (((26, WALK + 9), (30, WALK + 16), (29, WALK + 24)), (2, 1)),
)
# the courses under the paving: (first row, how tall, its stones: (left edge, how long, tone, the corner it has lost))
COURSES = (
    (WALK + 14, 9, ((2, 15, 3.0, ('left', 3)), (17, 14, 2.5, None))),
    (WALK + 23, 9, ((3, 9, 2.6, None), (12, 12, 3.1, None), (24, 9, 2.3, ('right', 3)))),
    (WALK + 32, 19, ((1, 14, 2.7, None), (15, 17, 2.3, None))),
)


def gripped(size):
    """The roots alone, each over its own shade."""
    out = blank(*size)
    for number, (path, thick) in enumerate(GRIP):
        grow(out, path, thick, 47 + number * 5, 'bark', base=0.5, swell=0.3)

    return painted(outlined(out), 'moat')


def held_block():
    """A paving stone of the old road on the courses of the pier that bore it, in the grip of the tree's roots."""
    # it is one of the nearer ones
    line = WALK + HELD + WATER + 3
    foot = line + UNDER
    stones = Stones(WIDE + ROOM * 2, foot)
    for row, tall, course in COURSES:
        for left, long, tone, chip in course:
            ashlar(stones, (ROOM + left, row), (long, tall), tone, chip=chip)

    # the paving hangs over them, and their first rows lie in its shade
    stones.add(slice(WALK + 14, WALK + 16), slice(None), -1.2)
    ashlar(stones, (ROOM, WALK), (WIDE, 14), 4.0, 'odd', ('right', 5))
    worn(stones, (ROOM, WALK, ROOM + WIDE, WALK + 14), 61, 0.6)
    stones.put(WALK + 9, ROOM + 1, np.full(WIDE - 2, 2.0), 'odd')
    stones.put(WALK + 10, ROOM + 1, np.full(WIDE - 2, 4.8), 'odd')
    wetted(cushions(stones, [(ROOM + 1, ROOM + 14, 5), (ROOM + 12, ROOM + 27, 3), (ROOM + 25, ROOM + 32, 4)], 5), line, 61)
    weed(stones, line)
    whole = lined(stones.painted(), False)
    whole.alpha_composite(gripped(whole.size))

    return drowned(sunlit(whole, SUN['moat'], 0.3, 1), line, 47)


def weed(stones, line):
    """The weed at the water's edge, a band of it with a torn upper edge, longer in the joints."""
    ragged = noise((WIDE + ROOM * 2, 2), (5, 2), 63)[0]
    for x in np.flatnonzero(~np.isnan(stones.tones[line - 1])):
        for up in range(3 + round(ragged[x] * 2.4)):
            stones.put(line - 1 - up, x, (2.0 + min(2, up) * 0.8,), 'moss')


def shorter(tree, rows=16, back=8, fork=(31, 40, 13)):
    """Its tallest branch as many rows shorter, still with its own tip: the bird that sits on it is seen against
    the woods of the far shore, not white on the white of the temple."""
    left, right, foot = fork
    tip = tree.crop((left, 0, right, foot))
    out = clear(*tree.size)
    out.paste(tree.crop((0, foot + rows - 1, *tree.size)), (0, foot + rows - 1))
    out.paste(tree.crop((0, 0, 24, foot + rows - 1)), (0, 0))
    out.paste(tree.crop((36, foot + 3, tree.width, foot + rows - 1)), (36, foot + 3))
    out.alpha_composite(tip, (left - back, rows))

    return out


def roost():
    """The near painting's dead tree from its stone up, its bark gone where the birds have sat, a line of
    the moat's dark along its right so it stands out from the bright water."""
    rgb, solid = parts_of(shorter(dead_tree().crop((14, 0, 63, 68))))
    up = 1 - np.arange(solid.shape[0])[:, None] / solid.shape[0]
    white = np.clip(up * 0.5 + noise(solid.shape[::-1], (6, 5), 3) * 0.22, 0, 0.5)[..., None]
    lit = (rgb.sum(-1) > 480)[..., None]
    pale = picture(np.where(lit, rgb + (np.array((250, 243, 214)) - rgb) * white, rgb), solid)
    tree = lay(clear(pale.width + 1, pale.height), pale, 0, pale.height - 1)
    rgb, solid = parts_of(tree)
    left, above = np.pad(solid, ((0, 0), (1, 0)))[:, :-1], np.pad(solid, ((1, 0), (0, 0)))[:-1]
    edge = ~solid & (left | above)

    return picture(np.where(edge[..., None], np.array(OUTLINE['moat'], float), rgb), solid | edge)
