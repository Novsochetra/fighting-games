"""The step over the sunk cart: what the water left standing of the dike between the knoll and the breach, a
stump of clay that goes down into the flood however high it stands. The fallen palm's roots come down
over it and hold its turf."""

from pd_kit_atlas import WALK, lay
from pd_kit_fields import top
from pd_zone_fields_shore import PEWTER
from pd_zone_fields_tools import blank, picture
from pd_zone_fields_under import strand, undercut

WIDE, TALL, CREST = 58, 82, 22
# its two sides ([row under the crest, column]): undercut on the left, slumped to the right
BODY = dict(
    sides=(((0, 20), (5, 17), (12, 21), (20, 23), (28, 19), (38, 13), (50, 6), (59, 3)),
           ((0, 37), (6, 40), (14, 38), (22, 41), (32, 46), (44, 51), (59, 56))),
    mark=20, deep=99, step=2, patches=3, bundles=(((36, 1), (43, 10), (40, 24), 1.4), ((23, 2), (18, 12), (22, 30), 1)),
)
# start, bend, end and thickness of the palm's roots: behind the stump, then round its face
BEHIND = (((10, 0), (8, 14), (17, 32), 2.2), ((15, 0), (20, 10), (24, 28), 2), ((19, 0), (32, 12), (32, 30), 2.4))
ROUND = (((11, 4), (9, 26), (18, 58), 1.8), ((20, 2), (38, 20), (35, 52), 2), ((17, 20), (27, 34), (24, 56), 1))


def stump():
    out = blank(WIDE, TALL)
    for spec in BEHIND:
        strand(out, *spec)
    body = undercut((WIDE, TALL - CREST), BODY, 191)
    out[CREST:] = lay(out[CREST:], body)
    grass = top(26, 173, 'lr')[WALK - 6:WALK + 11]
    out[CREST - 6:CREST + 11, 16:42] = lay(out[CREST - 6:CREST + 11, 16:42], grass)
    for spec in ROUND:
        strand(out, *spec)

    return picture(out)


def stump_rings(beat):
    """The flood against its foot: a broken lip of foam on both sides, the rings it sends out."""
    out = blank(WIDE + 14, 3)
    for x in range(out.shape[1]):
        far = min(abs(x - 15), abs(x - 56))
        if far < 5 and (x + beat) % 4:
            out[1, x] = (*PEWTER, 235)
        if 5 + beat <= far < 9 + beat and (x < 14 or x > 58) and (x * 3 + beat) % 5:
            out[2, x] = (*PEWTER, 170 - beat * 25)
        if far < 3 and x % 2 == beat % 2:
            out[0, x] = (*PEWTER, 180)

    return picture(out)


def stump_pieces():
    return {'fields-stump': stump(), **{f'fields-stump-rings-{beat}': stump_rings(beat) for beat in range(4)}}
