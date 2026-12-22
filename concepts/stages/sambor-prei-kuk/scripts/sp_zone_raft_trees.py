"""The great trees of the Old Moat's islets, grown for their place: a crown of leaf clumps at many depths, each lit
on its upper left and cool under it, sky and pale boughs between them, on the painted trunk with its flutes.
Called by sp_zone_raft_isles.py.
"""
from dataclasses import dataclass

import numpy as np

from sp_layers_west_kit import image, rgba, turned
from sp_zone_raft_boats import dress, footless
from sp_zone_raft_flank import BARK, Flank, crown_shade, shaded_side
from sp_zone_raft_leaves import OLIVE, RUST, clump, settled


@dataclass
class Tree:
    """`clumps`: (middle x and y, half width, half height, tone), the furthest first; those from `over` on hang in front
    of the boughs, each `(points, width at its foot, width at its end)`"""
    size: tuple
    leaves: list
    # the row down to which its crown's shade lies on the boughs
    shade: int
    trunk: tuple
    clumps: list
    over: int
    boughs: list
    seed: int
    # the trunk's first and last column where the shade of the crown ends on it, and the row it ends on at each
    shaded: tuple
    flank: Flank


def let_in(xs, ys, foot):
    """where a bough still shows over the trunk it leaves: its flutes run on down into the trunk's, no two to one row"""

    return ys <= foot - (xs // 2 * 7) % 19


def bough(out, points, thick, thin, seed, shade):
    """round, pale on its upper left and cool under it, its bark drawn out along it"""
    ys, xs = np.mgrid[0:out.shape[0], 0:out.shape[1]].astype(float)
    lengths = [np.hypot(x1 - x0, y1 - y0) for (x0, y0), (x1, y1) in zip(points, points[1:])]
    near, tone, gone = np.full(xs.shape, np.inf), np.zeros(xs.shape), 0
    for (x0, y0), (x1, y1), long in zip(points, points[1:], lengths):
        along = ((xs - x0) * (x1 - x0) + (ys - y0) * (y1 - y0)) / long ** 2
        t = np.clip(along, 0, 1)
        off_x, off_y = xs - x0 - (x1 - x0) * t, ys - y0 - (y1 - y0) * t
        share = (gone + long * t) / sum(lengths)
        half = (thick + (thin - thick) * share ** 0.8) / 2
        # it grows out of what it stands on: no round end there
        far = np.where((gone == 0) & (along < 0), np.inf, np.hypot(off_x, off_y) / half)
        streak = np.sin((off_x - off_y) * 2.2 + share * 8 + seed) * 0.5
        lit = 2.9 - (off_x * 0.62 + off_y * 0.78) / half * 2.4 + streak - np.clip((shade - ys) / 12, 0, 1.6)
        closer = far < near
        near, tone = np.where(closer, far, near), np.where(closer, lit, tone)
        gone += long

    seen = (near <= 1) & let_in(xs, ys, points[0][1])
    out[seen] = np.array([(*ink, 255) for ink in BARK], float)[np.clip(np.rint(tone), 0, 5).astype(int)][seen]


def grown(tree):
    width, height = tree.size
    out, rng = np.zeros((height, width, 4)), np.random.default_rng(tree.seed)
    for box in tree.clumps[:tree.over]:
        clump(out, box, tree.leaves, rng)

    left, top = tree.trunk
    # the painted trunk from under its old crown down, its broad side turned to the sun
    trunk = rgba(turned(footless(dress('tree-tall-a'), 2)))[top:, 58:118]
    seen = trunk[..., 3] > 0
    area = out[height - len(trunk):, left:left + trunk.shape[1]]
    area[seen] = trunk[seen]
    shaded_side(out, left + 24, tree.flank)
    for number, (points, thick, thin) in enumerate(tree.boughs):
        bough(out, points, thick, thin, number + tree.seed, tree.shade)

    crown_shade(out, *tree.shaded, tree.seed)
    for box in tree.clumps[tree.over:]:
        clump(out, box, tree.leaves, rng)

    return image(settled(out))


KAPOK = Tree(
    size=(196, 200), leaves=RUST, shade=92, trunk=(66, 100), seed=4, shaded=((80, 108), (116, 146)),
    flank=Flank(top=92, knot=(58, 5), roots=[(26, 17, 4), (15, 8, 5)],
                bends=[(92, 0), (84, -1), (76, 0), (66, 1), (58, 2), (50, 0), (43, -1), (34, 0), (24, 2), (0, 5)]),
    clumps=[
        (62, 56, 34, 15, 1.4), (124, 58, 38, 15, 1.2), (92, 40, 48, 18, 1.8), (166, 66, 17, 10, 1.6), (30, 70, 18, 9, 1.9),
        (48, 40, 38, 19, 3.2), (138, 42, 38, 18, 2.7), (92, 26, 46, 20, 3.4),
        (22, 62, 20, 11, 3.3), (60, 72, 17, 9, 2.9), (106, 66, 15, 8, 2.4), (148, 78, 19, 10, 2.5), (178, 66, 14, 9, 2.2), (12, 80, 10, 6, 2.8),
    ],
    over=5,
    boughs=[
        ([(96, 122), (98, 100), (120, 84), (146, 66), (158, 52)], 9, 3), ([(94, 122), (95, 90), (102, 62), (100, 36)], 8, 4),
        ([(91, 132), (90, 112), (84, 99), (62, 83), (42, 62), (34, 46)], 9, 3), ([(70, 89), (56, 86), (30, 74)], 4, 2),
        ([(126, 80), (150, 82), (170, 74)], 4, 2),
    ],
)
# spare: lower, its crown drawn out to the right. By the far landing it hid the round tower
FAR = Tree(
    size=(158, 168), leaves=OLIVE, shade=74, trunk=(40, 121), seed=9, shaded=((54, 82), (112, 138)),
    flank=Flank(top=66, knot=(46, 6), roots=[(19, 13, 5)],
                bends=[(66, -1), (58, 0), (47, 2), (40, 1), (33, -1), (26, 0), (16, 1), (0, 3)]),
    clumps=[
        (50, 46, 32, 13, 1.3), (96, 50, 36, 13, 1.1), (76, 34, 42, 15, 1.7), (132, 54, 18, 9, 1.6),
        (44, 34, 32, 16, 3.1), (110, 38, 34, 15, 2.6), (78, 22, 38, 17, 3.3),
        (18, 52, 17, 9, 3.2), (52, 62, 14, 8, 2.8), (92, 58, 13, 7, 2.3), (122, 66, 17, 9, 2.5), (144, 54, 13, 8, 2.3),
    ],
    over=4,
    boughs=[
        ([(71, 104), (75, 86), (92, 71), (116, 56), (128, 44)], 8, 3), ([(68, 112), (68, 80), (72, 52), (76, 34)], 7, 3),
        ([(65, 114), (64, 98), (58, 84), (44, 71), (26, 54)], 8, 2), ([(98, 66), (118, 70), (134, 62)], 3, 2),
    ],
)

# the pod tree's boughs on the tower's side, cut back: (the columns and rows that go, the leaves at the end of what
# went, where they grow now)
CUT_BACK = [((0, 9, 40, 34), (9, 20, 21, 31), (29, 19)), ((0, 35, 24, 62), (2, 44, 12, 52), (15, 43))]


def pods():
    """the pod tree, its boughs on the tower's side short, so the tower's crown is first seen clear of leaves"""
    whole = footless(dress('kapok'), 2)
    values = rgba(whole)
    for left, top, right, bottom in (box for box, *_ in CUT_BACK):
        values[top:bottom, left:right] = 0

    picture = image(values)
    for _, leaves, at in CUT_BACK:
        picture.alpha_composite(whole.crop(leaves), at)

    return picture
