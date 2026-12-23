"""Roots: the ones that crawl over the blocks and hold them, and the ones let down through the vault that
hold a stone over the player's head until they let it go."""
from bm_props_falls import step
from bm_props_hides import rubble
from bm_props_lines import grow
from bm_props_matter import blank, drawn, lay
from bm_props_worn import chipped, shouldered, stained, sunlit


def rooted(out, branches, seed):
    """Each branch is (its points, how thick it is at both ends)."""
    for i, (points, thick) in enumerate(branches):
        grow(out, points, thick, seed + i)

    return out


# the sawn end of a root: pale raw wood in its bark, seen almost edge on
SAWN = ('...kk.', '..khhk', '.khhok', '.khhok', 'khhook', 'khhook', 'khoomk', 'khoomk', '.koomk', '..kkk.')
SAWN_INKS = dict(k=('root', 0.06), h=('straw', 0.84), o=('straw', 0.66), m=('straw', 0.5))


def crawling():
    """The raiders sawed it off and left its foot: down over two courses of the wall, then three ways into
    the soil, each by a joint of the stones."""
    out = blank(60, 31)
    rubble(out, [(48, 22, 11, 9), (33, 20, 16, 11), (14, 19, 20, 12), (0, 20, 15, 11), (21, 9, 19, 11), (3, 10, 19, 11)], 31, odd=(1, 4))
    chipped(stained(out, 34, 11, 14, 5, 2), (39, 9, 4), (58, 22, 3), seed=4)
    shouldered(sunlit(out, 5), 27, 10, 4, deep=2)
    rooted(out, [
        (((26, 15), (36, 18.4), (44, 19.4), (48, 23), (48.6, 30)), (2.6, 1.4)),
        (((17, 9), (18, 14), (14.4, 20), (15, 25), (13.6, 30)), (4, 2)),
        (((4, 4.4), (12, 6.6), (20, 10.6), (28, 15.6), (33, 20.6), (34.4, 26), (33, 30)), (8.6, 3)),
        (((33, 21), (38, 24), (39, 27)), (1.4, 1)),
    ], 40)

    return lay(out, drawn(SAWN, SAWN_INKS), 1, 0)


def gripping():
    """In from behind the block on the right and over the two it holds: one arm along the joint under the top
    course, two down it, none as thick as another."""
    out = blank(54, 33)
    rubble(out, [(0, 21, 18, 12), (17, 20, 17, 13), (5, 9, 21, 13), (25, 10, 13, 11)], 61, odd=(1, 2))
    chipped(stained(out, 9, 11, 13, 5, 2), (5, 9, 4), seed=5)
    sunlit(out, 7)
    rooted(out, [
        (((33, 13), (27, 18), (17, 20.6), (8, 21), (3, 25), (1.6, 32)), (3.4, 1.4)),
        (((41, 10), (33, 12), (26, 13), (24.6, 19), (18, 24), (17, 32)), (6, 2)),
        (((53, 20), (49, 13), (42, 10), (35.4, 14), (34.6, 22), (32, 32)), (9, 3)),
    ], 70)
    rubble(out, [(37, 14, 17, 19)], 65, odd=())

    return shouldered(sunlit(out, 7), 43, 10, 6, deep=2)


# down from the ceiling: the two behind the stone, the two of the twist, and the one in front by itself
BEHIND = ((((5, 0), (3, 12), (7, 24), (2, 40), (3, 50)), (4.4, 1)), (((33, 0), (35, 14), (32, 25), (36, 42), (34, 54)), (4, 1)))
TWIST = ((((19, 0), (25, 8), (19, 17), (24, 27), (29, 38), (26, 47), (30, 56)), (4.6, 1)),
         (((25, 0), (19, 8), (25, 17), (20, 27), (17, 37), (20, 46), (16, 53)), (4, 1)))
FRONT = (((11, 0), (13, 13), (9, 25), (12, 36), (7, 46), (9, 55)), (4.8, 1))
# the same roots with nothing in their grip: each swung back to where it hangs by itself
LOOSE = (
    (((5, 0), (3, 12), (6, 24), (3, 36), (5, 44)), (4.4, 1)),
    (((33, 0), (35, 14), (33, 25), (35, 36), (32, 50)), (4, 1)),
    (((11, 0), (13, 13), (10, 25), (13, 34), (11, 40)), (4.8, 1)),
)
LOOSE_TWIST = ((((19, 0), (25, 8), (19, 17), (23, 27), (21, 38), (24, 47), (22, 56)), (4.6, 1)),
               (((25, 0), (19, 8), (25, 17), (21, 26), (19, 33)), (4, 1)))
HAIRS = (((3, 14), (0, 19), (1, 24)), ((13, 16), (16, 20), (15, 25)), ((34, 18), (37, 22), (36, 27)))


def twisted(out, pair, seed):
    """Two strands wound once round each other, then apart."""
    (first, thick), (second, other) = pair
    grow(out, first, thick, seed)
    grow(out, second, other, seed + 1)

    return grow(out, first, thick, seed, part=(0.2, 0.42))


def hairy(out, seed):
    for i, points in enumerate(HAIRS):
        grow(out, points, (1.4, 1), seed + i, press=False)

    return out


def roots():
    """The roots alone, once they have let their stone go."""
    return twisted(rooted(hairy(blank(38, 58), 90), LOOSE, 80), LOOSE_TWIST, 84)


def held():
    """The stone in the grip of the roots, its foot 58 under the ceiling."""
    out = rooted(hairy(blank(38, 58), 90), BEHIND, 80)
    lay(out, step(), 3, 26)

    return rooted(twisted(out, TWIST, 84), (FRONT,), 82)
