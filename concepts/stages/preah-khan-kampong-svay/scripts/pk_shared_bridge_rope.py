"""The rope of the raiders' bridge over the breach (`pk_shared_bridge.py`): its rail, tied down to the boards, and the ends
of two lashings that hang under them."""
from pk_shared_lib import set_on
from pk_sheet import clear
from pk_wall_painted_bridge import level_rope, upright_rope

# all of it is laid out once, in the wall's own offsets, the walk line on WALK
FROM, TO, WALK = 728, 872, 24
ROPE_ENDS, ROPE_LOW = (750, 848), 10
# the loose boards, and the picture that holds them with the rope from post to post
GAP, LOOSE = (764, 828), (743, 849)
# the loose picture's height
HIGH = 87
TIES = (775, 796, 817, 837)
# the ends of the lashings that hang under the boards: where, and how long; one strand of each is a little longer
FRAYS = ((774, 10), (816, 7))


def rope_row(x, sag=0):
    """The rail's height over the boards: tied high to the posts, low in the middle."""
    low, high = ROPE_ENDS
    share = (x - low) / (high - low)

    return WALK - ROPE_LOW + sag - round((17 - ROPE_LOW + sag) * (2 * share - 1) ** 2)


def rail(sag=0):
    out = clear(HIGH, TO - FROM)
    rope = level_rope(ROPE_ENDS[1] - ROPE_ENDS[0])
    for x in TIES:
        top = rope_row(x, sag)
        # past the gap it is tied to the end that stands, which does not sag
        foot = WALK + 7 + sag if x < GAP[1] else WALK + 5
        out = set_on(out, upright_rope(foot - top), x - FROM, top)
    for x in range(*ROPE_ENDS):
        out = set_on(out, rope[:, [x - ROPE_ENDS[0]]], x - FROM, rope_row(x, sag))

    return out


def frays(drop=0):
    out = clear(HIGH, TO - FROM)
    for x, long in FRAYS:
        end = upright_rope(long)
        end[-2:, 0] = 0
        out = set_on(out, end, x - FROM, WALK + 6 + drop)

    return out
