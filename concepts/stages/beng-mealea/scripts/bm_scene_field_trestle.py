"""The raiders' stage at the road's end, painted as one thing where the ground's own picture is taken away: a stack
of baulks at its near side, four treads of new boards, and a landing on posts one can see the sunken court and the
water from the gallery's gutter through."""
from bm_props_matter import blank, lay, outlined, painted
from bm_props_parts import knot, mossed
from bm_scene_field_crib import crib
from bm_scene_field_hangs import loop, rope_end, vine
from bm_scene_field_stair import girted, post, strut, treads

# the picture's upper left corner in the zone
AT, SIZE = (1044, 118), (142, 98)
# each level as (from, to, the row a foot stands on)
LEVELS = [(1052, 1068, 144), (1068, 1084, 136), (1084, 1100, 128), (1100, 1148, 120), (1148, 1180, 128)]
# each post as (its left side, the row it starts under)
POSTS = [(1087, 128), (1103, 120), (1138, 120), (1170, 128)]
CRIB = (1046, 148)


def trestle():
    out = blank(*SIZE)
    foot = SIZE[1] + 6
    # no strut in the bay the water falls behind
    strut(out, (1147 - AT[0], 78), (1171 - AT[0], 22), 5)
    for i, (x, top) in enumerate(POSTS):
        post(out, x - AT[0], top + 6 - AT[1], foot, 90 + i, base=0.56 - 0.03 * (i % 2), pad=False)

    girted(out, 76, 38, 134, [x - AT[0] for x, _ in POSTS], 82)
    lay(out, crib(), CRIB[0] - AT[0], CRIB[1] - AT[1])
    treads(out, LEVELS, AT)
    for x, y in ((1104, 122), (1139, 122), (1171, 130)):
        knot(out, x - AT[0], y - AT[1] + 4)

    loop(out, 66, 14, 24, 8)
    rope_end(out, 122, 22, 20)
    vine(out, 112, 22, 17, 33)

    return painted(outlined(mossed(out, 6, 0.45, 2, only=('new_timber',)), but=('rope', 'leaf')), 'field')


TRESTLE = {'field-trestle': trestle}
